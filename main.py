from contextlib import asynccontextmanager
from database import init_db
from fastapi import FastAPI, HTTPException

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas import TaskCreate, TaskResponse
from crud import create_task, delete_task
from crud import get_tasks
from database import init_db, engine
from crud import get_task_by_id
from schemas import ChatRequest, ChatResponse
from agent import agent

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


@app.get("/tasks/{task_id}", response_model=TaskResponse)
async def read_task(
    task_id: int,
    db: AsyncSession = Depends(get_db)
):
    task = await get_task_by_id(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@app.delete("/tasks/{task_id}", response_model=TaskResponse)
async def delete_existing_task(
    task_id: int,
    db: AsyncSession = Depends(get_db)
):
    task = await delete_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@app.post("/chat", response_model=ChatResponse)
async def chat_with_agent(request: ChatRequest):

    result = await agent.ainvoke({
        "messages": [
            {
                "role": "user",
                "content": request.message
            }
        ]
    })

    final_response = result["messages"][-1].content

    return ChatResponse(response=final_response)