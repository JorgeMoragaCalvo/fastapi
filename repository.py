from typing import List, Optional
from models import Todo, TodoUpdate, Priority
from exceptions import TodoNotFoundError

class TodoRepository:
    def __init__(self):
        self._todos = [
            Todo(todo_id=1, todo_name='Sports', todo_description='Go to the gym', priority=Priority.HIGH),
            Todo(todo_id=2, todo_name='Read', todo_description='Read 10 pages', priority=Priority.MEDIUM),
            Todo(todo_id=3, todo_name='Shop', todo_description='Go to shopping', priority=Priority.LOW),
            Todo(todo_id=4, todo_name='Study', todo_description='Study for the exam', priority=Priority.MEDIUM),
            Todo(todo_id=5, todo_name='Piano', todo_description='Play piano for 30 minutes', priority=Priority.HIGH),
        ]
        self._next_id = 6

    def get_all(self, limit: Optional[int] = None) -> List[Todo]:
        if limit:
            return self._todos[:limit]
        return self._todos.copy()

    def get_by_id(self, todo_id: int) -> Todo:
        for todo in self._todos:
            if todo.todo_id == todo_id:
                return todo
        raise TodoNotFoundError(f'todo with id {todo_id} not found')

    def create(self, todo_data: Todo) -> Todo:
        new_todo = Todo(
            todo_id=self._next_id,
            todo_name=todo_data.todo_name,
            todo_description=todo_data.todo_description,
            priority=todo_data.priority
        )
        self._todos.append(new_todo)
        print(f"Todo added. Current list size: {len(self._todos)}")
        self._next_id += 1
        return new_todo

    def update(self, todo_id: int, todo_data: TodoUpdate) -> Todo:
        for todo in self._todos:
            if todo.todo_id == todo_id:
                update_data = todo_data.model_dump(exclude_unset=True)
                for field, value in update_data.items():
                    setattr(todo, field, value) # setattr(x, 'y', v) is equivalent to x.y = v
                return todo
        raise TodoNotFoundError(f"Todo with id {todo_id} not found")

    def delete(self, todo_id: int) -> Todo:
        for idx, todo in enumerate(self._todos):
            if todo.todo_id == todo_id:
                return self._todos.pop(idx)
        raise TodoNotFoundError(f"Todo with id {todo_id} not found")
