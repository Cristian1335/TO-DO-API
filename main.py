from fastapi import Depends, FastAPI, HTTPException, Query
from typing import Annotated
from sqlmodel import Session, select
from database import create_db_and_tables, get_session
from models import Task, User, TaskCreate, UserCreate, TaskPublic, UserPublic, UserUpdate

app = FastAPI()

#----- Inicio de DB -----
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

session_dep = Annotated[Session, Depends(get_session)]

# --------------- API - PATHS ------------
#Home
@app.get("/")
def home():
    return {"message": "Primer endpoint en el que entiendo genuinamente algo que construyo!!"}

#---------------------------- TASKS ENDPOINTS ---------------------------------

#listar tareas
@app.get("/tasks", response_model=list[TaskPublic])
def read_tasks(
    session: session_dep,
    offset: int = 0,
    limit: Annotated[int, Query(le=10)] = 10
):
    tasks = session.exec(select(Task).offset(offset).limit(limit)).all()
    return tasks

#crear tarea
@app.post("/tasks",response_model=TaskPublic)
def create_task(task: TaskCreate, session: session_dep):
    db_task = Task.model_validate(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

#eliminar tarea
@app.delete("/tasks/{task_id}")
def delete_task(task_id:int, session: session_dep):
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail={"message": "Tarea no encontrada"})
    session.delete(task)
    session.commit()
    return {"message": "Tarea eliminada exitosamente"}

#-------------------------- USERS ENDPOINTS -----------------------------
#lista de usuarios
@app.get("/users", response_model=list[UserPublic])
def read_users(session: session_dep, offset: int = 0, limit: Annotated[int, Query(le=100)]=100):
    users = session.exec(select(User).offset(offset).limit(limit)).all()
    return users

#usuario por id
@app.get("/users/{user_id}", response_model=UserPublic)
def read_user(user_id:int, session: session_dep):
    user = session.get(User,user_id)
    if not user:
        raise HTTPException(status_code=404, detail={"message":"User not found"})
    return user

#Crear un usuario
@app.post("/users", response_model= UserPublic)
def create_user(user: UserCreate, session: session_dep):
    db_user = User.model_validate(user)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user         

#actualizar usuario - aun falta definir bien los atributos que puede tener. sujeto a modificacion
@app.patch("/users/{user_id}", response_model=UserPublic)
def update_user(user_id:int, user: UserUpdate, session: session_dep):
    db_user = session.get(User,user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail={"message":"user not found"})
    user_data = user.model_dump(exclude_unset=True)
    db_user.sqlmodel_update(user_data) 
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user         
