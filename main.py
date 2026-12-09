from fastapi import FastAPI

from routes.task_routes import router as task_router
from routes.user_routes import router as user_router

from database.connection import engine, Base

# Import models so SQLAlchemy registers them
from models.user_model import User
from models.task_model import Task


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI()

app.include_router(task_router)
app.include_router(user_router)