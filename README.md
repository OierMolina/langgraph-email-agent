# LangGraph Email Agent

Agente LangGraph que analiza emails y propone tareas cuando detecta acciones pendientes, fechas limite o seguimientos necesarios.

## Objetivo

Este proyecto implementa un flujo con LangGraph para analizar emails empresariales y decidir si debe generarse una propuesta de tarea.

Para cada email, el agente:

- analiza el asunto y el contenido
- decide si existe una accion pendiente
- devuelve una propuesta de tarea cuando aplica
- indica prioridad y motivo de la decision

## Ejemplo

Entrada:

- Asunto: `Factura atrasada`
- Contenido: `Buenos dias, te recuerdo que manana tienes que mandarme la factura sin falta`

Salida esperada:

- requiere propuesta de tarea: `True`
- titulo de la tarea propuesta: `Enviar factura pendiente`
- prioridad propuesta: `alta`

## Instalacion

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

## Ejecucion

Modo demo con el dataset de ejemplo:

```powershell
python -m src.main
```

Modo analisis de un email concreto:

```powershell
python -m src.main --subject "Factura atrasada" --body "Buenos dias, te recuerdo que manana tienes que mandarme la factura sin falta"
```

Si `GROQ_API_KEY` esta disponible, el agente usa Groq para clasificar el email y generar la propuesta de tarea. Si no esta configurada, usa una heuristica local para que la demo siga funcionando.

## Dataset

El archivo [data/emails.json](c:/Users/Oier/langgraph-email-agent/data/emails.json) contiene emails de ejemplo con casos que:

- si deben generar propuesta de tarea
- no deben generar propuesta de tarea
- incluyen prioridad esperada y resultado de referencia

## Flujo

El agente sigue un flujo sencillo:

1. recibe un email
2. analiza si requiere accion
3. genera una propuesta de tarea estructurada si aplica
4. devuelve el resultado final con prioridad y motivo

## Salida

La salida del agente incluye:

- `requires_task`
- `task_title`
- `task_description`
- `priority`
- `reason`

## Estructura

```text
.
|-- data/
|   `-- emails.json
|-- src/
|   |-- email_agent/
|   |   |-- __init__.py
|   |   |-- agent.py
|   |   |-- graph.py
|   |   |-- loader.py
|   |   |-- models.py
|   |   |-- nodes.py
|   |   `-- prompts.py
|   `-- main.py
|-- .env.example
|-- .gitignore
|-- README.md
`-- requirements.txt
```
