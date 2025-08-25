import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

import asyncio
import random
from datetime import datetime, timedelta, timezone
from typing import Sequence

from faker import Faker
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from logger_config import get_logger
from database.db import SessionLocal
from database.models import Group, Teacher, Subject, Student, Grade

logger = get_logger(__name__)
fake = Faker()


async def _bulk_create_by_names(
    session: AsyncSession,
    model,
    field: str,
    values: Sequence[str],
):
    """Create objects model"""
    objs = [model(**{field: v}) for v in values]
    session.add_all(objs)
    await session.flush()
    return objs


async def seed() -> None:
    """Fill BD with faked data"""
    async with SessionLocal() as session:
        groups = await _bulk_create_by_names(
            session, Group, "name", ["AD-101", "AD-102", "AD-103"]
        )

        teachers_cnt = random.randint(3, 5)
        teachers = await _bulk_create_by_names(
            session, Teacher, "full_name", [fake.name() for _ in range(teachers_cnt)]
        )

        subjects_cnt = random.randint(5, 8)
        subjects: list[Subject] = []
        for _ in range(subjects_cnt):
            subjects.append(
                Subject(
                    name=fake.unique.job()[:100],
                    teacher_id=random.choice(teachers).id,
                )
            )
        session.add_all(subjects)
        await session.flush()

        students_cnt = random.randint(30, 50)
        students: list[Student] = []
        for _ in range(students_cnt):
            students.append(
                Student(
                    full_name=fake.name(),
                    group_id=random.choice(groups).id,
                )
            )
        session.add_all(students)
        await session.flush()

        now = datetime.now(timezone.utc)
        grades: list[Grade] = []
        for st in students:
            k = random.randint(10, 20)
            for _ in range(k):
                when = now - timedelta(
                    days=random.randint(0, 365),
                    hours=random.randint(0, 23),
                    minutes=random.randint(0, 59),
                )
                grades.append(
                    Grade(
                        student_id=st.id,
                        subject_id=random.choice(subjects).id,
                        grade=random.randint(1, 12),
                        date_received=when,
                    )
                )

        session.add_all(grades)
        await session.commit()

        total_students = (
            await session.execute(select(func.count()).select_from(Student))
        ).scalar_one()
        total_grades = (
            await session.execute(select(func.count()).select_from(Grade))
        ).scalar_one()
        logger.info(
            "Seed completed: students=%s, grades=%s", total_students, total_grades
        )


if __name__ == "__main__":
    asyncio.run(seed())
