from __future__ import annotations

import json
import os
import re
from urllib import error, request

from src.email_agent.models import EmailAgentState, TaskProposal
from src.email_agent.prompts import SYSTEM_PROMPT, build_user_prompt


ACTION_HINTS = (
    "recuerda",
    "tienes que",
    "por favor",
    "confirmes",
    "corrigelo",
    "corrige",
    "reenviamelo",
    "enviar",
    "mandarme",
    "mandar",
    "seguimiento",
)

URGENT_HINTS = ("hoy", "manana", "sin falta", "urgente", "esta manana", "antes de")
LOW_SIGNAL_HINTS = ("gracias", "para vuestro conocimiento", "no se requiere ninguna accion", "solo queria")


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def heuristic_task_proposal(state: EmailAgentState) -> TaskProposal:
    full_text = _normalize(f"{state['subject']} {state['body']}")
    requires_task = any(token in full_text for token in ACTION_HINTS) and not any(
        token in full_text for token in LOW_SIGNAL_HINTS
    )

    if not requires_task:
        return TaskProposal(
            requires_task=False,
            task_title=None,
            task_description=None,
            priority=None,
            reason="El email parece informativo y no contiene una accion pendiente clara.",
        )

    priority = "alta" if any(token in full_text for token in URGENT_HINTS) else "media"
    subject = state["subject"].strip()
    body = state["body"].strip()
    task_title = subject if len(subject) <= 60 else f"Gestionar: {subject[:50].strip()}..."
    task_description = f"Accion propuesta a partir del email: {body}"

    return TaskProposal(
        requires_task=True,
        task_title=task_title,
        task_description=task_description,
        priority=priority,
        reason="El email contiene una solicitud o recordatorio con accion pendiente.",
    )


def openai_task_proposal(state: EmailAgentState) -> TaskProposal:
    api_key = os.getenv("OPENAI_API_KEY")
    model_name = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    payload = {
        "model": model_name,
        "input": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": build_user_prompt(
                    subject=state["subject"],
                    body=state["body"],
                    sender=state["sender"],
                    received_at=state["received_at"],
                ),
            },
        ],
        "text": {
            "format": {
                "type": "json_schema",
                "name": "task_proposal",
                "schema": TaskProposal.model_json_schema(),
            }
        },
    }
    req = request.Request(
        "https://api.openai.com/v1/responses",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    with request.urlopen(req, timeout=60) as response:
        body = json.loads(response.read().decode("utf-8"))

    output_text = body.get("output_text")
    if output_text:
        return TaskProposal.model_validate_json(output_text)

    for item in body.get("output", []):
        for content in item.get("content", []):
            if content.get("type") == "output_text" and content.get("text"):
                return TaskProposal.model_validate_json(content["text"])

    raise ValueError("OpenAI response did not contain structured output text.")


def analyze_email_node(state: EmailAgentState) -> EmailAgentState:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        proposal = heuristic_task_proposal(state)
        return state | proposal.model_dump()

    try:
        proposal = openai_task_proposal(state)
    except (error.URLError, error.HTTPError, ValueError, TimeoutError):
        proposal = heuristic_task_proposal(state)
    return state | proposal.model_dump()
