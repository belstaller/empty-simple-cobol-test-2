from fastapi import APIRouter

from src.application.dtos.task_dtos import CreateTaskDTO
from src.application.use_cases.create_task_use_case import CreateTaskUseCase
from src.infrastructure.repositories.in_memory_task_repository import InMemoryTaskRepository

router = APIRouter(prefix="/tasks", tags=["tasks"])
_repository = InMemoryTaskRepository()
_use_case = CreateTaskUseCase(_repository)


@router.post("")
def create_task(payload: CreateTaskDTO):
    return _use_case.execute(payload)
