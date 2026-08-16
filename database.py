from sqlmodel import Field, Session, SQLModel, create_engine, select
from dotenv import load_dotenv
import os

load_dotenv() 
db_user = os.getenv("DB_USER") 
db_password = os.getenv("DB_PASSWORD") 
db_host = os.getenv("DB_HOST") 
db_name = os.getenv("DB_NAME") 

url_connection = f'mysql+pymysql://{db_user}:{db_password}@{db_host}:3307/{db_name}'

engine = create_engine(url_connection) 

def create_db_and_tables():
    SQLModel.metadata.create_all(engine) 

def get_session():
    with Session(engine) as session:
        yield session
