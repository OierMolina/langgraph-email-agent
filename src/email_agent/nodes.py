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


def _heuristic_task_title(subject: str, body: str) -> str:
    normalized = _normalize(f"{subject} {body}")

    if "factura" in normalized and any(token in normalized for token in ("mandarme", "enviar", "mandar")):
        return "Enviar factura pendiente"
    if "confirm" in normalized and "reunion" in normalized:
        return "Confirmar asistencia a reunion"
    if any(token in normalized for token in ("corrigelo", "corrige", "error")) and "informe" in normalized:
        return "Corregir informe pendiente"
    if "seguimiento" in normalized and "cliente" in normalized:
        return "Enviar seguimiento al cliente"

    subject = subject.strip()
    return subject if len(subject) <= 60 else f"Gestionar: {subject[:50].strip()}..."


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
    body = state["body"].strip()
    task_title = _heuristic_task_title(state["subject"], body)
    task_description = f"Accion pendiente detectada en el email: {body}"

    return TaskProposal(
        requires_task=True,
        task_title=task_title,
        task_description=task_description,
        priority=priority,
        reason="El email contiene una solicitud o recordatorio con accion pendiente.",
    )


def groq_task_proposal(state: EmailAgentState) -> TaskProposal:
    api_key = os.getenv("GROQ_API_KEY")
    model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    schema_json = json.dumps(TaskProposal.model_json_schema(), ensure_ascii=True)
    payload = {
        "model": model_name,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": (
                    f"{build_user_prompt(state['subject'], state['body'], state['sender'], state['received_at'])}\n\n"
                    "Devuelve solo JSON valido que cumpla exactamente este esquema:\n"
                    f"{schema_json}"
                ),
            },
        ],
        "temperature": 0,
        "response_format": {"type": "json_object"},
    }
    req = request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    with request.urlopen(req, timeout=60) as response:
        response_body = json.loads(response.read().decode("utf-8"))

    choices = response_body.get("choices", [])
    if not choices:
        raise ValueError("Groq response did not include choices.")

    content = choices[0].get("message", {}).get("content")
    if not content:
        raise ValueError("Groq response did not include message content.")

    return TaskProposal.model_validate_json(content)


def analyze_email_node(state: EmailAgentState) -> EmailAgentState:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        proposal = heuristic_task_proposal(state)
        return state | proposal.model_dump()

    try:
        proposal = groq_task_proposal(state)
    except (error.URLError, error.HTTPError, ValueError, TimeoutError):
        proposal = heuristic_task_proposal(state)
    return state | proposal.model_dump()
