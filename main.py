from fastapi import FastAPI
from src.utils.db import Base , Engine , get_db
from src.task.models import TaskModel 

Base.metadata.create_all(bind=Engine)


app = FastAPI(title="THIS IS MY TASK MANAGEMENT APPLICATION" , description="hello i am vinay , cse student from iiit nagpur and i am creating this application to manage the tasks") 
