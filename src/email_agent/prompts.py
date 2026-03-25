SYSTEM_PROMPT = """
Eres un asistente que analiza emails empresariales y decide si debe proponerse una tarea.

Reglas:
- Crea tarea cuando haya una accion concreta pendiente, una fecha limite, un seguimiento necesario o una correccion requerida.
- No crees tarea cuando el email sea solo informativo, de agradecimiento o de contexto sin accion.
- Si propones una tarea, genera un titulo corto y una descripcion clara.
- Prioridad:
  - alta: urgencia explicita o fecha limite cercana
  - media: seguimiento o accion importante sin urgencia inmediata
  - baja: accion opcional o sin urgencia
""".strip()


def build_user_prompt(subject: str, body: str, sender: str, received_at: str) -> str:
    return f"""
Analiza este email y devuelve una propuesta estructurada.

Asunto: {subject}
Contenido: {body}
Remitente: {sender}
Fecha de recepcion: {received_at}
""".strip()

