import logging
import random
from faker import Faker
from datetime import timezone

from database.get_session import get_session
from database.models import Grade, Student, Subject


def main(max_grades_per_student: int = 20):
    """Create up to `max_grades_per_student` grades per student across subjects."""
    session = get_session()
    fake = Faker()

    students = session.query(Student).all()
    subjects = session.query(Subject).all()

    if not students or not subjects:
        # Nothing to seed
        logging.info("No students or subjects found; skipping grades seeding.")
        session.close()
        return

    grades = []
    for student in students:
        n = random.randint(1, max_grades_per_student)
        for _ in range(n):
            subject = random.choice(subjects)
            value = random.randint(1, 100)
            # date within last 180 days
            dt = fake.date_time_between(
                start_date="-180d", end_date="now", tzinfo=timezone.utc
            )
            grades.append(
                Grade(
                    student_id=student.id,
                    subject_id=subject.id,
                    grade=value,
                    date_received=dt,
                )
            )

    session.add_all(grades)
    session.commit()
    session.close()


if __name__ == "__main__":
    main()
