from src.email_agent.loader import load_emails


def main() -> None:
    emails = load_emails()
    print(f"Dataset cargado correctamente: {len(emails)} emails")
    print("")

    for email in emails:
        print(f"- {email.id} | {email.subject}")
        print(f"  Remitente: {email.sender}")
        print(f"  Requiere tarea esperada: {email.should_create_task}")
        if email.proposed_task_title:
            print(f"  Tarea esperada: {email.proposed_task_title}")
        print("")


if __name__ == "__main__":
    main()
