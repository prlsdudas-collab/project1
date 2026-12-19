# StructLab Agent Hub (MVP)

Servicio backend que coordina agentes especializados de desarrollo mediante un proveedor LLM. Los agentes comparten el pedido, el plan y las entregas dentro de una misma ejecución; QA audita el conjunto antes de devolverlo.

## Qué hace esta primera versión
- Catálogo de especialistas: UI/UX, ingeniería, backend, geometría, Autodesk y QA.
- Enrutamiento inicial por palabras clave.
- Coordinador que genera un plan estructurado.
- Ejecución paralela de especialistas seleccionados.
- Revisión final de QA.
- Historial persistente SQLite.
- API protegida por X-StructLab-Token.

## Qué todavía no hace
- No lee ni modifica automáticamente GitHub.
- No ejecuta código generado ni corre pruebas de los cambios propuestos.
- No despliega la aplicación.
- No conecta los siete chats de ChatGPT: son conversaciones independientes. Este servicio es un equipo separado que usa un proveedor LLM mediante API.
- No integra cambios sin aprobación humana.

## Ejecutar localmente
Requiere Python 3.11+.

~~~bash
cd structlab/agent-hub
python -m venv .venv
# Windows PowerShell:
.venv/Scripts/Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -e ".[dev]"
# Copiar .env.example a .env y completar OPENAI_API_KEY y STRUCTLAB_ADMIN_TOKEN
uvicorn app.main:app --reload
~~~

API: http://127.0.0.1:8000. Documentación interactiva: /docs.

## Ejemplo de tarea
~~~bash
curl -X POST http://127.0.0.1:8000/tasks ^
  -H "Content-Type: application/json" ^
  -H "X-StructLab-Token: TU_TOKEN" ^
  -d "{\"description\":\"Diseñar un visor 2D de secciones con pruebas geométricas.\"}"
~~~

## Seguridad y uso de ingeniería
- Guardar claves solo en variables de entorno o secret manager; nunca en Git.
- Exponer el servicio solo detrás de HTTPS y controles de acceso.
- Las respuestas son propuestas, no pruebas de ejecución.
- Los cálculos estructurales deben resolverse con solvers deterministas y verificarse independientemente.
- Ningún resultado es certificación ni reemplaza revisión profesional.
