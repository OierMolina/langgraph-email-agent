# LangGraph Email Agent

Rama `main` con la base del proyecto y el dataset de ejemplo para la tarea.

## Contenido de esta rama

Esta rama incluye:

- configuracion base del entorno
- dependencias necesarias
- variables de entorno de ejemplo
- dataset de emails de ejemplo en `data/emails.json`

La implementacion del agente LangGraph se desarrolla en la rama `solucion`.

## Instalacion

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

## Dataset

El archivo `data/emails.json` contiene emails de ejemplo con:

- asunto
- contenido
- remitente
- fecha de recepcion
- indicador esperado de si deberia proponerse una tarea
- propuesta esperada en los casos aplicables
