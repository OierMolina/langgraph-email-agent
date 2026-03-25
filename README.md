# LangGraph Email Agent

Proyecto base para la tarea `DEV-110`, orientado al analisis de emails y a la futura generacion de propuestas de tareas con LangGraph.

## Objetivo de la rama `main`

La rama `main` deja preparado el entorno inicial:

- estructura del proyecto
- dependencias base
- variables de entorno de ejemplo
- dataset de emails de muestra
- punto de entrada sencillo para validar la carga de datos

La implementacion del agente y la logica de decision se desarrollaran en una rama de solucion.

## Estructura

```text
.
|-- data/
|   `-- emails.json
|-- src/
|   |-- email_agent/
|   |   |-- __init__.py
|   |   |-- loader.py
|   |   `-- models.py
|   `-- main.py
|-- .env.example
|-- .gitignore
|-- README.md
`-- requirements.txt
```

## Requisitos

- Python 3.11 o superior

## Instalacion

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

## Ejecucion

```powershell
python -m src.main
```

El script carga el dataset de ejemplo y muestra un resumen por consola para comprobar que la base del proyecto funciona correctamente.

## Dataset

El archivo `data/emails.json` contiene emails de ejemplo con:

- asunto
- contenido
- remitente
- fecha de recepcion
- indicador esperado sobre si deberia proponerse una tarea
- propuesta de tarea esperada

## Siguiente paso

Crear una rama como `solucion` para implementar:

- el estado del grafo
- nodos LangGraph
- clasificacion de emails
- generacion estructurada de propuestas de tareas

