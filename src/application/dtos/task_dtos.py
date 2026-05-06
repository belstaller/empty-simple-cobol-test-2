from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class CreateTaskDTO:
    title: str


@dataclass(frozen=True)
class TaskResponseDTO:
    id: UUID
    title: str
    completed: bool
