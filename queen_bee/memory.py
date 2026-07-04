"""In-memory note store."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


class Memory:
    def __init__(self, store_path: Path | None = None) -> None:
        self._store_path = store_path
        self._notes: list[dict] = []
        if store_path and store_path.exists():
            self._notes = json.loads(store_path.read_text())

    def add(self, text: str) -> dict:
        note = {"id": len(self._notes), "text": text, "created_at": datetime.utcnow().isoformat()}
        self._notes.append(note)
        self._persist()
        return note

    def search(self, query: str) -> list[dict]:
        # TODO: implement semantic/fuzzy search using embeddings
        q = query.lower()
        return [n for n in self._notes if q in n["text"].lower()]

    def list_all(self) -> list[dict]:
        return list(self._notes)

    def _persist(self) -> None:
        if self._store_path:
            self._store_path.write_text(json.dumps(self._notes, indent=2))
