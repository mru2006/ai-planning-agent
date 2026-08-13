from app.models.problem import (
    Subject,
    Teacher,
    Room,
    TimeSlot,
    TimetableProblem,
)

from app.constraints.checker import ConstraintChecker

from app.algorithms.backtracking import BacktrackingSolver


def create_test_problem():
    teachers = [
        Teacher(id="T1", name="Dr. Sharma"),
        Teacher(id="T2", name="Dr. Patil"),
    ]

    subjects = [
        Subject(
            id="S1",
            name="Artificial Intelligence",
            teacher_id="T1",
            student_count=30,
        ),
        Subject(
            id="S2",
            name="Database Systems",
            teacher_id="T2",
            student_count=25,
        ),
        Subject(
            id="S3",
            name="Operating Systems",
            teacher_id="T1",
            student_count=20,
        ),
    ]

    rooms = [
        Room(id="R1", name="Room 101", capacity=40),
        Room(id="R2", name="Room 102", capacity=30),
    ]

    time_slots = [
        TimeSlot(id="TS1", day="Monday", period=1),
        TimeSlot(id="TS2", day="Monday", period=2),
        TimeSlot(id="TS3", day="Monday", period=3),
    ]

    return TimetableProblem(
        subjects=subjects,
        teachers=teachers,
        rooms=rooms,
        time_slots=time_slots,
    )


def test_backtracking_finds_solution():
    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    solver = BacktrackingSolver(problem, checker)

    solution = solver.solve()

    assert solution is not None
    assert len(solution) == len(problem.subjects)


def test_backtracking_solution_is_valid():
    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    solver = BacktrackingSolver(problem, checker)

    solution = solver.solve()

    assert solution is not None

    for assignment in solution:
        assert checker.is_valid(assignment, [
            other
            for other in solution
            if other is not assignment
        ])


def test_backtracking_tracks_statistics():
    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    solver = BacktrackingSolver(problem, checker)

    solver.solve()

    assert solver.nodes_explored > 0
    assert solver.backtracks >= 0