from pydantic import BaseModel

class TodoBase(BaseModel):
    title:str
    description: str|None = None #default value is none
    completed: bool = False #if empty default value is False

class TodoCreate(TodoBase):
    pass 
 
class TodoUpdate(TodoBase):
    pass

class Todo(TodoBase):
    id:int
    class Config:
        from_attributes = True 
        