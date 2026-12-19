import asyncio
import json
import os
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from openai import AsyncOpenAI
from .agents import AGENTS, COORDINATOR_PROMPT, route_by_keywords

class ConfigurationError(RuntimeError):
    pass

class AgentHub:
    def __init__(self, db_path: str | None = None):
        self.db_path = db_path or os.getenv("STRUCTLAB_DB_PATH", "./data/agent_hub.sqlite3")
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self.model = os.getenv("STRUCTLAB_MODEL", "gpt-4.1-mini")
        key = os.getenv("OPENAI_API_KEY")
        self.client = AsyncOpenAI(api_key=key) if key else None
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY, created_at TEXT NOT NULL, description TEXT NOT NULL,
                status TEXT NOT NULL, result_json TEXT NOT NULL
            )""")

    async def _ask(self, system: str, prompt: str, json_mode: bool = False) -> str:
        if self.client is None:
            raise ConfigurationError("Falta OPENAI_API_KEY. Configurá la clave del proveedor en el servidor.")
        kwargs: dict[str, Any] = {
            "model": self.model,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}],
        }
        if json_mode:
            kwargs["response_format"] = {"type": "json_object"}
        response = await self.client.chat.completions.create(**kwargs)
        return response.choices[0].message.content or ""

    async def run_task(self, description: str, requested_agents: list[str] | None = None) -> dict[str, Any]:
        task_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat()
        selected = requested_agents or route_by_keywords(description)
        unknown = sorted(set(selected) - (set(AGENTS) - {"qa"}))
        if unknown:
            raise ValueError(f"Agentes desconocidos: {', '.join(unknown)}")

        plan_raw = await self._ask(COORDINATOR_PROMPT,
            f"Pedido del usuario:\n{description}\nAgentes disponibles: {', '.join(selected)}", json_mode=True)
        try:
            plan = json.loads(plan_raw)
        except json.JSONDecodeError as exc:
            raise RuntimeError("El coordinador devolvió un plan JSON inválido.") from exc

        planned = {item.get("agent"): item.get("task", description) for item in plan.get("tasks", [])}
        async def execute(agent_id: str):
            agent = AGENTS[agent_id]
            task = planned.get(agent_id, description)
            output = await self._ask(agent.system_prompt,
                f"Proyecto: StructLab – Estructuras II.\nTarea asignada: {task}\nPedido original: {description}\nEntregá una propuesta concreta y verificable.")
            return {"agent_id": agent_id, "agent_name": agent.name, "task": task, "output": output}

        results = await asyncio.gather(*(execute(agent_id) for agent_id in selected))
        qa_input = json.dumps({"pedido": description, "plan": plan, "entregas": results}, ensure_ascii=False)
        qa_output = await self._ask(AGENTS["qa"].system_prompt,
            "Auditá estas entregas. No supongas que el código fue ejecutado.\n" + qa_input)
        result = {
            "task_id": task_id, "created_at": created_at, "status": "review_required",
            "plan": plan, "agent_results": results, "qa_review": qa_output,
            "integration_policy": "No se modificó GitHub ni se desplegó código. La integración requiere revisión y aprobación humana."
        }
        with self._connect() as db:
            db.execute("INSERT INTO tasks VALUES (?, ?, ?, ?, ?)",
                (task_id, created_at, description, result["status"], json.dumps(result, ensure_ascii=False)))
        return result

    def get_task(self, task_id: str) -> dict[str, Any] | None:
        with self._connect() as db:
            row = db.execute("SELECT result_json FROM tasks WHERE id = ?", (task_id,)).fetchone()
        return json.loads(row[0]) if row else None

    def list_tasks(self, limit: int = 20) -> list[dict[str, Any]]:
        with self._connect() as db:
            rows = db.execute("SELECT result_json FROM tasks ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
        return [json.loads(row[0]) for row in rows]
