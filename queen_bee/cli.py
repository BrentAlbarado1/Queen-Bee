"""Interactive CLI for Queen-Bee."""

from __future__ import annotations

import cmd
from pathlib import Path

from .memory import Memory
from .tasks import TaskManager

DATA_DIR = Path.home() / ".queen-bee"


def _ensure_data_dir() -> Path:
    DATA_DIR.mkdir(exist_ok=True)
    return DATA_DIR


class QueenBeeCLI(cmd.Cmd):
    intro = "Queen-Bee  —  Personal AI Operating System\nType 'help' for commands.\n"
    prompt = "qb> "

    def __init__(self) -> None:
        super().__init__()
        d = _ensure_data_dir()
        self.memory = Memory(store_path=d / "notes.json")
        self.tasks = TaskManager(store_path=d / "tasks.json")

    # ── notes ────────────────────────────────────────────────────────────────

    def do_note(self, line: str) -> None:
        """note <text>  —  Save a note."""
        if not line.strip():
            print("Usage: note <text>")
            return
        n = self.memory.add(line.strip())
        print(f"Saved note #{n['id']}")

    def do_notes(self, _: str) -> None:
        """notes  —  List all notes."""
        notes = self.memory.list_all()
        if not notes:
            print("No notes yet.")
            return
        for n in notes:
            print(f"  [{n['id']}] {n['text']}")

    def do_search(self, line: str) -> None:
        """search <query>  —  Search notes."""
        results = self.memory.search(line.strip())
        if not results:
            print("No matches.")
            return
        for n in results:
            print(f"  [{n['id']}] {n['text']}")

    # ── tasks ────────────────────────────────────────────────────────────────

    def do_task(self, line: str) -> None:
        """task <title> [priority]  —  Add a task (priority defaults to 0)."""
        parts = line.rsplit(" ", 1)
        title = parts[0].strip()
        priority = 0
        if len(parts) == 2:
            try:
                priority = int(parts[1])
                # priority parsed; title is everything before it
            except ValueError:
                title = line.strip()
        if not title:
            print("Usage: task <title> [priority]")
            return
        t = self.tasks.add(title, priority)
        print(f"Added task '{t.title}' (priority {t.priority})")

    def do_done(self, line: str) -> None:
        """done <title>  —  Mark a task complete."""
        if self.tasks.complete(line.strip()):
            print("Task marked complete.")
        else:
            print("No matching task found.")

    def do_tasks(self, _: str) -> None:
        """tasks  —  List pending tasks, sorted by priority."""
        pending = self.tasks.list_pending()
        if not pending:
            print("No pending tasks.")
            return
        for t in pending:
            print(f"  [p={t.priority}] {t.title}")

    # ── misc ─────────────────────────────────────────────────────────────────

    def do_quit(self, _: str) -> bool:
        """quit  —  Exit Queen-Bee."""
        print("Goodbye.")
        return True

    do_exit = do_quit
    do_EOF = do_quit


def main() -> None:
    QueenBeeCLI().cmdloop()


if __name__ == "__main__":
    main()
