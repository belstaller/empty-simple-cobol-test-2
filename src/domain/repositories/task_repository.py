from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.task import Task


class TaskRepository(ABC):
    @abstractmethod
    def save(self, task: Task) -> Task:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, task_id: UUID) -> Task | None:
        raise NotImplementedError
