from fastapi import HTTPException

class TodoNotFoundError(Exception):
    pass

class TodoValidationError(Exception):
    pass

def todo_not_found_handler():
    raise HTTPException(status_code=404, detail='Todo not found')
