import logging
from database.get_session import get_session
from database.models import Group


def main():
    """Create 3 groups (used as a simple example/fixture)."""
    session = get_session()

    groups = session.query(Group).all()
    if groups:
        # groups already exist; skip seeding
        logging.info("Groups already exist; skipping groups seeding.")
        session.close()
        return

    groups = [Group(name=name) for name in ("Group A", "Group B", "Group C")]

    session.add_all(groups)
    session.commit()

    session.close()


if __name__ == "__main__":
    main()
