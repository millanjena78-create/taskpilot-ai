
import json

from langchain.tools import tool

from database import SessionLocal
from schemas import TaskCreate
from crud import create_task as save_task


from crud import get_tasks as fetch_tasks


@tool
async def create_task(title: str, description: str = "") -> str:
    """Create a new task in TaskPilot AI.
    
    Use this tool when the user asks to create or add a task.
    """
    
    async with SessionLocal() as db:
        task_data = TaskCreate(
            title=title,
            description=description
        )

        task = await save_task(db, task_data)

        tasks = await fetch_tasks(db)

        return json.dumps({
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "total_tasks": len(tasks)
        })



@tool
async def get_tasks() -> str:
    """Retrieve all tasks from TaskPilot AI.
    
    Use this tool when the user asks to view, list,
    or check their tasks.
    """

    async with SessionLocal() as db:
        tasks = await fetch_tasks(db)

        result = [
            {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "status": task.status
            }
            for task in tasks
        ]

        return json.dumps(
            {
                "total_tasks": len(tasks),
                "tasks": result
            }
        )