from typing import List, Optional
from repository import TodoRepository
from models import Todo, TodoUpdate

class TodoService:
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def get_todos(self, first_n: Optional[int] = None) -> List[Todo]:
        if first_n is not None and first_n <= 0:
            raise ValueError('first_n must be positive')
        return self.repository.get_all(first_n)

    def get_todo_by_id(self, todo_id: int) -> Todo:
        if todo_id <= 0:
            raise ValueError('todo_id must be positive')
        return self.repository.get_by_id(todo_id)

    def create_todo(self, todo_data: Todo) -> Todo:
        return self.repository.create(todo_data)

    def update_todo(self, todo_id: int, todo_data: TodoUpdate) -> Todo:
        if todo_id <= 0:
            raise ValueError('todo_id must be positive')
        return self.repository.update(todo_id, todo_data)

    def delete_todo(self, todo_id: int):
        if todo_id <= 0:
            raise ValueError('todo_id must be positive')
        return self.repository.delete(todo_id)