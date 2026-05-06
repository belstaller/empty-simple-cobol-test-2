from uuid import UUID

from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository


class InMemoryTaskRepository(TaskRepository):
    def __init__(self) -> None:
        self._storage: dict[UUID, Task] = {}

    def save(self, task: Task) -> Task:
        self._storage[task.id] = task
        return task

    def get_by_id(self, task_id: UUID) -> Task | None:
        return self._storage.get(task_id)
