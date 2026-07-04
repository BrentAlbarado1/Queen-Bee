"""Simple task manager."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


class Task:
    def __init__(self, title: str, priority: int = 0) -> None:
        self.title = title
        self.priority = priority
        self.done = False
        self.created_at = datetime.utcnow().isoformat()

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "priority": self.priority,
            "done": self.done,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, d: dict) -> "Task":
        t = cls(d["title"], d.get("priority", 0))
        t.done = d.get("done", False)
        t.created_at = d.get("created_at", "")
        return t


class TaskManager:
    def __init__(self, store_path: Path | None = None) -> None:
        self._store_path = store_path
        self._tasks: list[Task] = []
        if store_path and store_path.exists():
            data = json.loads(store_path.read_text())
            self._tasks = [Task.from_dict(d) for d in data]

    def add(self, title: str, priority: int = 0) -> Task:
        task = Task(title, priority)
        self._tasks.append(task)
        self._persist()
        return task

    def complete(self, title: str) -> bool:
        for task in self._tasks:
            if title.lower() in task.title.lower():
                task.done = True
                self._persist()
                return True
        return False

    def list_pending(self) -> list[Task]:
        return sorted(
            (t for t in self._tasks if not t.done),
            key=lambda t: t.priority,
            reverse=True,
        )

    def list_all(self) -> list[Task]:
        return sorted(self._tasks, key=lambda t: t.priority, reverse=True)

    def _persist(self) -> None:
        if self._store_path:
            self._store_path.write_text(
                json.dumps([t.to_dict() for t in self._tasks], indent=2)
            )
