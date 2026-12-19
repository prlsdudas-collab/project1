import os
import secrets

from fastapi import Depends, FastAPI, HTTPException, Security
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field

from .agents import AGENTS
from .orchestrator import AgentHub, ConfigurationError

app = FastAPI(
    title="StructLab Agent Hub",
    version="0.1.0",
    description="Coordinador de agentes de desarrollo para StructLab.",
)
hub = AgentHub()

# Declares the token header as an OpenAPI security scheme so Swagger UI
# displays its Authorize button and sends the header on protected requests.
structlab_token_header = APIKeyHeader(
    name="X-StructLab-Token",
    scheme_name="StructLabAdminToken",
    description="Ingresá el valor de STRUCTLAB_ADMIN_TOKEN configurado en Render.",
    auto_error=False,
)


class TaskRequest(BaseModel):
    description: str = Field(min_length=10, max_length=12000)
    agents: list[str] | None = None


def require_token(
    x_structlab_token: str | None = Security(structlab_token_header),
):
    expected = os.getenv("STRUCTLAB_ADMIN_TOKEN")
    if not expected:
        raise HTTPException(
            status_code=503,
            detail="STRUCTLAB_ADMIN_TOKEN no está configurado.",
        )
    if not x_structlab_token or not secrets.compare_digest(
        x_structlab_token, expected
    ):
        raise HTTPException(status_code=401, detail="Token inválido.")


@app.get("/health")
def health():
    return {"status": "ok", "service": "structlab-agent-hub"}


@app.get("/agents")
def list_agents(_: None = Depends(require_token)):
    return [
        {"id": agent.id, "name": agent.name, "mission": agent.mission}
        for agent in AGENTS.values()
    ]


@app.post("/tasks", dependencies=[Depends(require_token)])
async def create_task(request: TaskRequest):
    try:
        return await hub.run_task(request.description, request.agents)
    except ConfigurationError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Falló la ejecución multiagente: {exc}",
        ) from exc


@app.get("/tasks", dependencies=[Depends(require_token)])
def list_tasks(limit: int = 20):
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=422, detail="limit debe estar entre 1 y 100.")
    return hub.list_tasks(limit)


@app.get("/tasks/{task_id}", dependencies=[Depends(require_token)])
def get_task(task_id: str):
    result = hub.get_task(task_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada.")
    return result
