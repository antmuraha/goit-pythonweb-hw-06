import logging
import random
from faker import Faker

from database.get_session import get_session
from database.models import Student, Group


def main(count: int = 50):
    """Create between min_count and max_count students and assign to groups."""
    session = get_session()
    fake = Faker()

    groups = session.query(Group).all()
    if not groups:
        # fallback group
        logging.info("No groups found; creating a default group.")
        g = Group(name="Default Group")
        session.add(g)
        session.commit()
        groups = [g]

    students = []
    for _ in range(count):
        students.append(
            Student(full_name=fake.name(), group_id=random.choice(groups).id)
        )

    session.add_all(students)
    session.commit()
    session.close()


if __name__ == "__main__":
    main()
