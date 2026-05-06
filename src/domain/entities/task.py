from dataclasses import dataclass
from uuid import UUID, uuid4

from src.domain.value_objects.task_title import TaskTitle


@dataclass
class Task:
    id: UUID
    title: TaskTitle
    completed: bool = False

    @classmethod
    def create(cls, title: TaskTitle) -> "Task":
        return cls(id=uuid4(), title=title, completed=False)

    def mark_completed(self) -> None:
        self.completed = True
