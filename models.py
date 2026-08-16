from sqlmodel import Field, SQLModel

class TaskBase(SQLModel): #molde para tareas
    nombre: str
    descripcion: str | None = None
class UserBase(SQLModel): #molde para usuarios
    nombre: str
    edad: int | None = None
    email: str

class Task(TaskBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
class TaskPublic(TaskBase):
    id: int 
class TaskCreate(TaskBase):
    pass
class UserCreate(UserBase):
    contrasena: str
class User(UserBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    contrasena: str 
class UserPublic(UserBase):
    id: int 
class UserUpdate(UserBase):
    pass





    





