import argparse

from dotenv import load_dotenv

from src.email_agent.agent import EmailTaskAgent
from src.email_agent.loader import load_emails


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Analyze emails and propose tasks.")
    parser.add_argument("--subject", help="Email subject to analyze.")
    parser.add_argument("--body", help="Email body to analyze.")
    parser.add_argument("--sender", default="manual@demo.local", help="Sender address.")
    parser.add_argument("--received-at", default="2026-03-25T09:00:00Z", help="Received timestamp.")
    return parser


def print_result(result: dict) -> None:
    print(f"Asunto: {result['subject']}")
    print(f"Requiere propuesta de tarea: {result['requires_task']}")
    print(f"Motivo: {result['reason']}")
    if result["requires_task"]:
        print(f"Prioridad propuesta: {result['priority'] or 'n/a'}")
        if result["task_title"]:
            print(f"Titulo de la tarea propuesta: {result['task_title']}")
        if result["task_description"]:
            print(f"Descripcion de la tarea propuesta: {result['task_description']}")
    else:
        print("Propuesta de tarea: no aplica")
    print("")


def main() -> None:
    load_dotenv()
    parser = build_parser()
    args = parser.parse_args()
    agent = EmailTaskAgent()

    if args.subject and args.body:
        result = agent.analyze_email(
            subject=args.subject,
            body=args.body,
            sender=args.sender,
            received_at=args.received_at,
        )
        print_result(result)
        return

    print("Ejecutando demo con dataset de ejemplo")
    print("")
    for email in load_emails():
        result = agent.analyze_email(
            subject=email.subject,
            body=email.body,
            sender=email.sender,
            received_at=email.received_at,
        )
        print_result(result)


if __name__ == "__main__":
    main()
