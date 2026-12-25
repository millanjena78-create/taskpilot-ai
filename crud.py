from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from models import Task
from schemas import TaskCreate
from schemas import TaskCreate, TaskUpdate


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



async def get_task_by_id(db: AsyncSession, task_id: int):
    result = await db.execute(
        select(Task).where(Task.id == task_id)
    )

    task = result.scalar_one_or_none()

    return task


async def update_task(
    db: AsyncSession,
    task_id: int,
    task_data: TaskUpdate
):
    task = await get_task_by_id(db, task_id)

    if task is None:
        return None

    update_data = task_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(task, key, value)

    await db.commit()
    await db.refresh(task)

    return task


async def delete_task(db: AsyncSession, task_id: int):
    task = await get_task_by_id(db, task_id)

    if task is None:
        return None

    await db.delete(task)
    await db.commit()

    return task