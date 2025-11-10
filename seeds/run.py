"""Run all seeds in the correct order."""

from typing import Callable, List


def _run_all(scripts: List[Callable[[], None]]) -> None:
    """Run a list of synchronous seed callables sequentially."""
    for fn in scripts:
        print(f"Running {fn.__module__}.{fn.__name__}...")
        fn()
    print("All seeds complete.")


def main() -> None:
    from seeds import groups, teachers, subjects, students, grades

    order = [groups.main, teachers.main, subjects.main, students.main, grades.main]
    _run_all(order)


if __name__ == "__main__":
    main()
