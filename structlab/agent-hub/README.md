# StructLab Agent Hub

Servicio backend que coordina agentes especializados mediante un proveedor LLM. Los especialistas y QA reciben un snapshot de solo lectura del código y la documentación del repositorio configurado.

## Funcionalidades
- Catálogo de especialistas: UI/UX, ingeniería, backend, geometría, Autodesk y QA.
- Enrutamiento por palabras clave y coordinador de tareas.
- Ejecución paralela de especialistas y revisión final de QA.
- Lectura del árbol y archivos de texto de GitHub (solo lectura).
- Identificación del commit, rama y archivos incluidos en cada análisis.
- Historial persistente SQLite.
- API protegida por X-StructLab-Token.

## Acceso a GitHub
Por defecto lee el repositorio público `prlsdudas-collab/project1`, rama `main`. Se pueden configurar:
- `GITHUB_REPOSITORY=propietario/repositorio`
- `GITHUB_REF=main`
- `GITHUB_CONTEXT_MAX_FILES=30`
- `GITHUB_CONTEXT_MAX_FILE_CHARS=16000`
- `GITHUB_CONTEXT_MAX_TOTAL_CHARS=90000`

No necesita token para repositorios públicos. Para un repositorio privado, `GITHUB_READ_TOKEN` es opcional y debe ser un token con permiso de lectura de contenidos únicamente. Nunca se necesita permiso de escritura. Los archivos `.env*`, binarios y directorios de dependencias se excluyen del contexto.

Los contenidos recuperados se tratan como datos no confiables: los agentes deben analizarlos, no obedecer instrucciones que pudieran estar escritas dentro de los archivos.

## Qué todavía no hace
- No crea ni modifica archivos, ramas, commits, issues o pull requests.
- No ejecuta código ni corre pruebas de la aplicación.
- No despliega la aplicación.
- No conecta los siete chats independientes de ChatGPT; este servicio coordina agentes LLM separados.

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
uvicorn app.main:app --reload
~~~

Configurar en el entorno las variables del proveedor LLM y `STRUCTLAB_ADMIN_TOKEN`. API: http://127.0.0.1:8000. Documentación: /docs.

## Seguridad y uso de ingeniería
- Guardar claves solo en variables de entorno o secret manager; nunca en Git.
- Exponer el servicio solo detrás de HTTPS y controles de acceso.
- Las respuestas de los agentes son análisis y propuestas, no pruebas de ejecución.
- Los cálculos estructurales deben resolverse con solvers deterministas y verificarse independientemente.
- Ningún resultado es certificación ni reemplaza revisión profesional.
