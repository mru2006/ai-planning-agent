from app.constraints.checker import ConstraintChecker
from tests.test_backtracking import create_test_problem


def test_valid_assignment():
    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    assignment = {
        "subject_id": "S1",
        "teacher_id": "T1",
        "room_id": "R1",
        "time_slot_id": "TS1",
    }

    assert checker.is_valid(assignment, [])


def test_wrong_teacher_is_rejected():
    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    assignment = {
        "subject_id": "S1",
        "teacher_id": "T2",
        "room_id": "R1",
        "time_slot_id": "TS1",
    }

    assert not checker.is_valid(assignment, [])


def test_room_capacity_is_rejected():
    problem = create_test_problem()

    problem.subjects[0].student_count = 31

    checker = ConstraintChecker(problem)

    assignment = {
        "subject_id": "S1",
        "teacher_id": "T1",
        "room_id": "R2",
        "time_slot_id": "TS1",
    }

    assert not checker.is_valid(assignment, [])

def test_teacher_time_conflict_is_rejected():
    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    existing_schedule = [
        {
            "subject_id": "S1",
            "teacher_id": "T1",
            "room_id": "R1",
            "time_slot_id": "TS1",
        }
    ]

    new_assignment = {
        "subject_id": "S3",
        "teacher_id": "T1",
        "room_id": "R2",
        "time_slot_id": "TS1",
    }

    assert not checker.is_valid(
        new_assignment,
        existing_schedule,
    )


def test_room_time_conflict_is_rejected():
    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    existing_schedule = [
        {
            "subject_id": "S1",
            "teacher_id": "T1",
            "room_id": "R1",
            "time_slot_id": "TS1",
        }
    ]

    new_assignment = {
        "subject_id": "S2",
        "teacher_id": "T2",
        "room_id": "R1",
        "time_slot_id": "TS1",
    }

    assert not checker.is_valid(
        new_assignment,
        existing_schedule,
    )


def test_unknown_reference_is_rejected():
    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    assignment = {
        "subject_id": "UNKNOWN",
        "teacher_id": "T1",
        "room_id": "R1",
        "time_slot_id": "TS1",
    }

    assert not checker.is_valid(assignment, [])