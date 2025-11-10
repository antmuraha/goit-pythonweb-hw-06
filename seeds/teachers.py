from faker import Faker

from database.get_session import get_session
from database.models import Teacher


def main(count: int = 5):
    """Create `count` teachers using Faker."""
    session = get_session()
    fake = Faker()

    teachers = [Teacher(full_name=fake.name()) for _ in range(count)]

    session.add_all(teachers)
    session.commit()

    session.close()


if __name__ == "__main__":
    main()
