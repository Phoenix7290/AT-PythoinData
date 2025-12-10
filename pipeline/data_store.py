"""
Centralized in-memory store for pipeline artifacts and statuses.
Each module will import this and set/get values.
"""

from typing import Any, Dict, Optional

# Artifacts produced by pipeline steps
artifacts: Dict[str, Any] = {
    # examples:
    # "page_path": "pagina_original.html",
    # "linhas": [...],
    # "dicionario_final": {...},
    # "df": pandas.DataFrame,
}

# Status report for each step
statuses: Dict[str, Dict[str, Optional[str]]] = {}

def set_artifact(key: str, value: Any) -> None:
    artifacts[key] = value

def get_artifact(key: str, default=None):
    return artifacts.get(key, default)

def set_status(step: str, ok: bool, message: Optional[str] = None) -> None:
    statuses[step] = {"ok": ok, "message": message}

def get_status(step: str):
    return statuses.get(step)

def summary() -> Dict[str, Dict[str, Optional[str]]]:
    return statuses
