from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from models import Task
from schemas import TaskCreate



async def create_task(db: AsyncSession, task_data: TaskCreate):
    new_task = Task(
        title=task_data.title,
        description=task_data.description
    )

    db.add(new_task)

    await db.commit()

    await db.refresh(new_task)

    return new_task



async def get_tasks(db: AsyncSession):
    result = await db.execute(select(Task))

    tasks = result.scalars().all()

    return tasks