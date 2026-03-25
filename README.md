# LangGraph Email Agent

Agente LangGraph que analiza emails y propone tareas cuando detecta acciones pendientes, fechas limite o seguimientos necesarios.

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

Si `OPENAI_API_KEY` esta disponible, el agente usa OpenAI para clasificar el email y generar la propuesta de tarea. Si no esta configurada, usa una heuristica local para que la demo siga funcionando.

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

