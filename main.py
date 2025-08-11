from typing import List, Optional
from models import Todo, TodoUpdate
from service import TodoService
from repository import TodoRepository
from exceptions import TodoNotFoundError
from fastapi import FastAPI, HTTPException, Query, Depends

_repository_instance = None

# Dependency injection
def get_todo_service():
    global _repository_instance
    if _repository_instance is None:
        _repository_instance = TodoRepository()
    return TodoService(_repository_instance)
api = FastAPI(
    title='Todo API',
    description='A simple Todo management API',
    version='1.0.0'
)

@api.get('/todos/{todo_id}', response_model=Todo, summary='Get a specific todo',
         description='Retrieve a todo by its unique identifier')
def get_todo(todo_id: int, service: TodoService = Depends(get_todo_service)):
    try:
        return service.get_todo_by_id(todo_id=todo_id)
    except (TodoNotFoundError, ValueError):
        raise HTTPException(status_code=404, detail=f'Todo with id {todo_id} not found')

@api.get('/todos', response_model=List[Todo], summary='Get all todos',
         description="Retrieve all todos, optionally limited by first_n parameter")
def get_todos(
        first_n: Optional[int] = Query(None, gt=0, description='Number of todos to return'),
        service: TodoService = Depends(get_todo_service)):
    try:
        return service.get_todos(first_n=first_n)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@api.post('/todos', response_model=Todo, status_code=201, summary='Create a new todo',
          description='Create a new todo item')
def create_todo(todo: Todo, service: TodoService = Depends(get_todo_service)):
    return service.create_todo(todo_data=todo)

@api.put('/todos/{todo_id}', response_model=Todo, summary='Update a todo',
         description='Update an existing todo by its ID')
def update_todo(todo_id: int, updated_data: TodoUpdate, service: TodoService = Depends(get_todo_service)):
    try:
        return service.update_todo(todo_id=todo_id, todo_data=updated_data)
    except (TodoNotFoundError, ValueError):
        raise HTTPException(status_code=404, detail=f'Todo not found with id {todo_id}')

@api.delete('/todos/{todo_id}', response_model=Todo, summary='Delete a todo',
            description='Delete a todo by its ID')
def delete_todo(todo_id: int, service: TodoService = Depends(get_todo_service)):
    try:
        return service.delete_todo(todo_id=todo_id)
    except (TodoNotFoundError, ValueError):
        raise HTTPException(status_code=404, detail=f'Todo not found with id {todo_id}')

# class Priority(IntEnum):
#     LOW = 3
#     MEDIUM = 2
#     HIGH = 1
#
# class TodoBase(BaseModel):
#     todo_name: str = Field(..., min_length=3, max_length=512, description='Name of the todo')
#     todo_description: str = Field(..., description='Description of the todo')
#     priority: Priority = Field(default=Priority.LOW, description='Priority of the todo')
#
# class TodoCreate(TodoBase):
#     pass
#
# class Todo(TodoBase):
#     todo_id: int = Field(..., description='Unique identifier of the todo')
#
# class TodoUpdate(BaseModel):
#     todo_name: Optional[str] = Field(None, min_length=3, max_length=512, description='Name of the todo')
#     todo_description: Optional[str] = Field(None, description='Description of the todo')
#     priority: Optional[Priority] = Field(None, description='Priority of the todo')
#
# all_todos = [
#     Todo(todo_id=1, todo_name='Sports', todo_description='Go to the gym', priority=Priority.HIGH),
#     Todo(todo_id=2, todo_name='Read', todo_description='Read 10 pages', priority=Priority.MEDIUM),
#     Todo(todo_id=3, todo_name='Shop', todo_description='Go to shopping', priority=Priority.LOW),
#     Todo(todo_id=4, todo_name='Study', todo_description='Study fot the exam', priority=Priority.MEDIUM),
#     Todo(todo_id=5, todo_name='Piano', todo_description='Play piano for 30 minutes', priority=Priority.HIGH),
# ]
#
# @api.get('/todos/{todo_id}', response_model=Todo)
# def get_todo(todo_id: int):
#     for todo in all_todos:
#         if todo.todo_id == todo_id:
#             return todo
#     raise HTTPException(status_code=404, detail='Todo id not found')
#
# @api.get('/todos', response_model=List[Todo])
# def get_todos(first_n: int = None):
#     if first_n:
#         return all_todos[:first_n]
#     else:
#         return all_todos
#
# @api.post('/todos', response_model=Todo)
# def create_todo(todo: TodoCreate): # before (todo: dict)
#     new_todo_id = max(todo.todo_id for todo in all_todos) + 1
#     new_todo = Todo(
#         todo_id=new_todo_id,
#         todo_name=todo.todo_name,
#         todo_description=todo.todo_description
#     )
#     all_todos.append(new_todo)
#     return new_todo
#
# @api.put('/todos/{todo_id}', response_model=Todo)
# def update_todo(todo_id: int, updated_todo: TodoUpdate):
#     for todo in all_todos:
#         if todo.todo_id == todo_id:
#             if updated_todo.todo_name is not None:
#                 todo.todo_name = updated_todo.todo_name
#             if updated_todo.todo_description is not None:
#                 todo.todo_description = updated_todo.todo_description
#             if updated_todo.priority is not None:
#                 todo.priority = updated_todo.priority
#             return todo
#     raise HTTPException(status_code=404, detail='Todo not found')
#
# @api.delete('/todos/{todo_id}', response_model=Todo)
# def delete_todo(todo_id: int):
#     for idx, todo in enumerate(all_todos):
#         if todo.todo_id == todo_id:
#             deleted_todo = all_todos.pop(idx)
#             return deleted_todo
#     raise HTTPException(status_code=404, detail='Todo not found')