from tests.test_backtracking import create_test_problem

from app.constraints.checker import ConstraintChecker
from app.algorithms.genetic_algorithm import GeneticAlgorithmSolver


def test_genetic_algorithm_returns_solution():

    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    solver = GeneticAlgorithmSolver(
        problem,
        checker,
        population_size=10,
        generations=20,
    )

    solution = solver.solve()

    assert solution is not None
    assert len(solution) == len(problem.subjects)


def test_genetic_algorithm_tracks_statistics():

    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    solver = GeneticAlgorithmSolver(
        problem,
        checker,
        population_size=10,
        generations=20,
    )

    solver.solve()

    assert solver.generations_completed > 0
    assert solver.best_fitness <= 0


def test_perfect_chromosome_has_zero_fitness():

    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    solver = GeneticAlgorithmSolver(
        problem,
        checker,
    )

    chromosome = [
        {
            "subject_id": "S1",
            "teacher_id": "T1",
            "room_id": "R1",
            "time_slot_id": "TS1",
        },
        {
            "subject_id": "S2",
            "teacher_id": "T2",
            "room_id": "R2",
            "time_slot_id": "TS2",
        },
        {
            "subject_id": "S3",
            "teacher_id": "T1",
            "room_id": "R1",
            "time_slot_id": "TS3",
        },
    ]

    fitness = solver._fitness(chromosome)

    assert fitness == 0


def test_conflict_is_counted_once():

    problem = create_test_problem()
    checker = ConstraintChecker(problem)

    solver = GeneticAlgorithmSolver(
        problem,
        checker,
    )

    chromosome = [
        {
            "subject_id": "S1",
            "teacher_id": "T1",
            "room_id": "R1",
            "time_slot_id": "TS1",
        },
        {
            "subject_id": "S2",
            "teacher_id": "T2",
            "room_id": "R2",
            "time_slot_id": "TS2",
        },
        {
            "subject_id": "S3",
            "teacher_id": "T1",
            "room_id": "R1",
            "time_slot_id": "TS1",
        },
    ]

    fitness = solver._fitness(chromosome)

    assert fitness == -2