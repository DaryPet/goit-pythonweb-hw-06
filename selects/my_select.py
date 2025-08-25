import asyncio
from sqlalchemy import select, func, desc
from sqlalchemy.ext.asyncio import AsyncSession

from database.db import SessionLocal
from database.models import Student, Grade, Subject, Teacher, Group
from logger_config import get_logger

logger = get_logger(__name__)


async def select_1(session: AsyncSession):
    result = await session.execute(
        select(Student.full_name, func.avg(Grade.grade).label("avg_grade"))
        .join(Grade)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(5)
    )
    return result.all()


async def select_2(session: AsyncSession, subject_id: int):
    result = await session.execute(
        select(Student.full_name, func.avg(Grade.grade).label("avg_grade"))
        .join(Grade)
        .where(Grade.subject_id == subject_id)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(1)
    )
    return result.first()


async def select_3(session: AsyncSession, subject_id: int):
    result = await session.execute(
        select(Group.name, func.avg(Grade.grade).label("avg_grade"))
        .join(Student, Student.group_id == Group.id)
        .join(Grade, Grade.student_id == Student.id)
        .where(Grade.subject_id == subject_id)
        .group_by(Group.id)
    )
    return result.all()


async def select_4(session: AsyncSession):
    result = await session.execute(select(func.avg(Grade.grade)))
    return result.scalar_one()


async def select_5(session: AsyncSession, teacher_id: int):
    result = await session.execute(
        select(Subject.name).where(Subject.teacher_id == teacher_id)
    )
    return result.scalars().all()


async def select_6(session: AsyncSession, group_id: int):
    result = await session.execute(
        select(Student.full_name).where(Student.group_id == group_id)
    )
    return result.scalars().all()


async def select_7(session: AsyncSession, group_id: int, subject_id: int):
    result = await session.execute(
        select(Student.full_name, Grade.grade)
        .join(Grade)
        .where(Student.group_id == group_id, Grade.subject_id == subject_id)
    )
    return result.all()


async def select_8(session: AsyncSession, teacher_id: int):
    result = await session.execute(
        select(func.avg(Grade.grade))
        .join(Subject, Grade.subject_id == Subject.id)
        .where(Subject.teacher_id == teacher_id)
    )
    return result.scalar_one()


async def select_9(session: AsyncSession, student_id: int):
    result = await session.execute(
        select(Subject.name)
        .join(Grade)
        .where(Grade.student_id == student_id)
        .group_by(Subject.id)
    )
    return result.scalars().all()


async def select_10(session: AsyncSession, student_id: int, teacher_id: int):
    result = await session.execute(
        select(Subject.name)
        .join(Grade)
        .where(Grade.student_id == student_id, Subject.teacher_id == teacher_id)
        .group_by(Subject.id)
    )
    return result.scalars().all()


async def main():
    async with SessionLocal() as session:
        logger.info(await select_1(session))
        logger.info(await select_2(session, subject_id=1))
        logger.info(await select_3(session, subject_id=1))
        logger.info(await select_4(session))
        logger.info(await select_5(session, teacher_id=1))
        logger.info(await select_6(session, group_id=1))
        logger.info(await select_7(session, group_id=1, subject_id=1))
        logger.info(await select_8(session, teacher_id=1))
        logger.info(await select_9(session, student_id=1))
        logger.info(await select_10(session, student_id=1, teacher_id=1))


if __name__ == "__main__":
    asyncio.run(main())
