import logging
import random
from faker import Faker

from database.get_session import get_session
from database.models import Subject, Teacher


def main(count: int = 8):
    """Create `count` subjects and assign them to existing teachers.

    If there are no teachers in DB, a fallback teacher will be created.
    """
    session = get_session()
    fake = Faker()

    teachers = session.query(Teacher).all()
    if not teachers:
        # fallback teacher
        logging.info("No teachers found; creating a default teacher.")
        t = Teacher(full_name=fake.name())
        session.add(t)
        session.commit()
        teachers = [t]

    subjects = []
    for _ in range(count):
        name = fake.word().capitalize()
        teacher = random.choice(teachers)
        subjects.append(Subject(name=name, teacher_id=teacher.id))

    session.add_all(subjects)
    session.commit()
    session.close()


if __name__ == "__main__":
    main()
