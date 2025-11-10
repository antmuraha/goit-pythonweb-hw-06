from sqlalchemy import func, asc, desc
from database.get_session import get_session
from database.models import Student, Grade, Subject, Group, Teacher


def get_student():
    session = get_session()
    row = session.query(Student).order_by(asc(Student.id)).first()
    return row.full_name


def get_teacher():
    session = get_session()
    row = session.query(Teacher).order_by(asc(Teacher.id)).first()
    return row.full_name


def get_group():
    session = get_session()
    row = session.query(Group).order_by(asc(Group.id)).first()
    return row.name


def get_subject():
    session = get_session()
    row = session.query(Subject).order_by(asc(Subject.id)).first()
    return row.name


def select_1():
    """Find the 5 students with the highest grade in all subjects."""
    session = get_session()
    rows = (
        session.query(Student.full_name, func.avg(Grade.grade).label("avg_grade"))
        .join(Grade)
        .group_by(Student.full_name)
        .order_by(desc("avg_grade"))
        .limit(5)
        .all()
    )
    return rows


def select_2(subject_name):
    """Find the student with the highest average grade in a specific subject."""
    session = get_session()
    rows = (
        session.query(
            Subject.name, Student.full_name, func.avg(Grade.grade).label("avg_grade")
        )
        .join(Grade, Grade.student_id == Student.id)
        .join(Subject, Subject.id == Grade.subject_id)
        .where(Subject.name == subject_name)
        .group_by(Subject.name, Student.full_name, Grade.grade)
        .order_by(desc("avg_grade"))
        .first()
    )
    return rows


def select_3(subject_name):
    """Find the average score in groups in a particular subject."""
    session = get_session()

    rows = (
        session.query(
            Group.name.label("group_name"), func.avg(Grade.grade).label("avg_grade")
        )
        .join(Student, Student.group_id == Group.id)
        .join(Grade, Grade.student_id == Student.id)
        .join(Subject, Subject.id == Grade.subject_id)
        .filter(Subject.name == subject_name)
        .group_by(Group.id, Group.name)
        .all()
    )
    return rows


def select_4():
    """Find the average score in a stream (across the entire grade table)."""
    session = get_session()
    rows = (
        session.query(Group.name, func.avg(Grade.grade).label("avg_grade"))
        .join(Student, Student.id == Grade.student_id)
        .join(Group, Student.group_id == Group.id)
        .group_by(Group.name)
        .all()
    )

    return rows


def select_5(teacher_name):
    """Find which courses a particular teacher teaches."""
    session = get_session()
    rows = (
        session.query(Subject.name)
        .join(Subject.teacher)
        .filter(Subject.teacher.has(full_name=teacher_name))
        .all()
    )
    return rows


def select_6(group_name):
    """Find a list of students in a particular group."""
    session = get_session()
    rows = (
        session.query(Student.full_name)
        .join(Group)
        .filter(Group.name == group_name)
        .all()
    )
    return rows


def select_7(group_name, subject_name):
    """Find the grades of students in a particular group in a particular subject."""
    session = get_session()
    rows = (
        session.query(Student.full_name, Grade.grade)
        .join(Grade, Grade.student_id == Student.id)
        .join(Subject, Subject.id == Grade.subject_id)
        .join(Group, Group.id == Student.group_id)
        .filter(Group.name == group_name, Subject.name == subject_name)
        .all()
    )
    return rows


def select_8():
    """Find the average score that a particular teacher gives in his subjects."""
    session = get_session()
    rows = (
        session.query(
            Teacher.full_name.label("teacher_name"),
            func.avg(Grade.grade).label("avg_grade"),
        )
        .join(Subject, Subject.teacher_id == Teacher.id)
        .join(Grade, Grade.subject_id == Subject.id)
        .group_by(Teacher.full_name)
        .all()
    )
    return rows


def select_9(student_name):
    """Find a list of courses that a particular student attends."""
    session = get_session()
    rows = (
        session.query(Subject.name)
        .join(Grade, Grade.subject_id == Subject.id)
        .join(Student, Student.id == Grade.student_id)
        .filter(Student.full_name == student_name)
        .group_by(Student.full_name, Subject.name)
        .order_by(asc(Student.full_name))
        .all()
    )
    return rows


def select_10(teacher_name, student_name):
    """List of courses that a particular teacher teaches to a particular student."""
    session = get_session()
    rows = (
        session.query(Subject.name)
        .join(Subject.teacher)
        .join(Grade, Grade.subject_id == Subject.id)
        .join(Student, Student.id == Grade.student_id)
        .filter(
            Subject.teacher.has(full_name=teacher_name),
            Student.full_name == student_name,
        )
        .group_by(Subject.name)
        .all()
    )
    return rows


if __name__ == "__main__":
    student = get_student()
    print(f"First student in the database: {student}")
    teacher = get_teacher()
    print(f"First teacher in the database: {teacher}")
    group = get_group()
    print(f"First group in the database: {group}")
    subject = get_subject()
    print(f"First subject in the database: {subject}")

    print(f"\nSelect 1: {select_1.__doc__}")
    for row in select_1():
        print(row)

    print(f"\nSelect 2: {select_2.__doc__}")
    for row in select_2(subject):
        print(row)

    print(f"\nSelect 3: {select_3.__doc__}")
    for row in select_3(subject):
        print(row)

    print(f"\nSelect 4: {select_4.__doc__}")
    for row in select_4():
        print(row)

    print(f"\nSelect 5: {select_5.__doc__}")
    for row in select_5(teacher):
        print(row)

    print(f"\nSelect 6: {select_6.__doc__}")
    for row in select_6(group):
        print(row)

    print(f"\nSelect 7: {select_7.__doc__}")
    for row in select_7(group, subject):
        print(row)

    print(f"\nSelect 8: {select_8.__doc__}")
    for row in select_8():
        print(row)

    print(f"\nSelect 9: {select_9.__doc__}")
    for row in select_9(student):
        print(row)

    print(f"\nSelect 10: {select_10.__doc__}")
    for row in select_10(teacher, student):
        print(row)
