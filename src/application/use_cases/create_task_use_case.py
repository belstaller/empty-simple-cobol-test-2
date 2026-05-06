from src.application.dtos.task_dtos import CreateTaskDTO, TaskResponseDTO
from src.domain.entities.task import Task
from src.domain.repositories.task_repository import TaskRepository
from src.domain.value_objects.task_title import TaskTitle


class CreateTaskUseCase:
    def __init__(self, task_repository: TaskRepository) -> None:
        self._task_repository = task_repository

    def execute(self, dto: CreateTaskDTO) -> TaskResponseDTO:
        task = Task.create(TaskTitle(dto.title))
        saved = self._task_repository.save(task)
        return TaskResponseDTO(id=saved.id, title=saved.title.value, completed=saved.completed)
