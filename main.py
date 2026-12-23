from contextlib import asynccontextmanager
from database import init_db
from fastapi import FastAPI

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas import TaskCreate, TaskResponse
from crud import create_task
from crud import get_tasks
from database import init_db, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await engine.dispose()

app = FastAPI(title="TaskPilot AI",lifespan=lifespan)


@app.get("/")
async def root():
    return {"message": "TaskPilot AI is running"}


@app.post("/tasks", response_model=TaskResponse)
async def create_new_task(
    task_data: TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    new_task = await create_task(db, task_data)

    return new_task


@app.get("/tasks", response_model=list[TaskResponse])
async def read_tasks(db: AsyncSession = Depends(get_db)):
    tasks = await get_tasks(db)
    return tasks
