
from fastapi import FastAPI

from routes.task_routes import router as task_router
from routes.user_routes import router as user_router
from routes.profile_routes import router as profile_router

from database.connection import engine, Base
from fastapi.middleware.cors import CORSMiddleware

# Import models so SQLAlchemy registers them
from models.user_model import User
from models.task_model import Task
from models.profile_model import Profile


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI()

app.include_router(task_router)
app.include_router(user_router)
app.include_router(profile_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8081",
        "http://127.0.0.1:8081",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/test-login")
def test_login():
    return {
        "message": "Login route connection successful"
    }