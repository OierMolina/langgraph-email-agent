from src.email_agent.graph import build_email_graph
from src.email_agent.models import EmailAgentState


class EmailTaskAgent:
    def __init__(self) -> None:
        self.graph = build_email_graph()

    def analyze_email(self, subject: str, body: str, sender: str, received_at: str) -> dict:
        initial_state: EmailAgentState = {
            "subject": subject,
            "body": body,
            "sender": sender,
            "received_at": received_at,
        }
        result = self.graph.invoke(initial_state)
        return dict(result)
