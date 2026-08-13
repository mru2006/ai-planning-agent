from typing import Dict, Any

from app.constraints.checker import ConstraintChecker

from app.algorithms.backtracking import (
    BacktrackingSolver,
)

from app.algorithms.astar import (
    AStarSolver,
)

from app.algorithms.genetic_algorithm import (
    GeneticAlgorithmSolver,
)


class PlanningAgent:
    """
    AI Planning Agent.

    Coordinates different AI search and optimization
    algorithms to generate a timetable.
    """

    def __init__(self, problem):

        self.problem = problem

        self.checker = ConstraintChecker(
            problem
        )

    def solve(
        self,
        algorithm: str = "auto"
    ) -> Dict[str, Any]:
        """
        Solve the planning problem.

        Supported algorithms:
        - backtracking
        - astar
        - genetic
        - auto
        """

        selected_algorithm = self._select_algorithm(
            algorithm
        )

        # =====================================
        # BACKTRACKING
        # =====================================

        if selected_algorithm == "backtracking":

            solver = BacktrackingSolver(
                self.problem,
                self.checker,
            )

            solution = solver.solve()

            return {
                "algorithm": "Backtracking + MRV",
                "solution": solution,
                "nodes_explored": (
                    solver.nodes_explored
                ),
                "backtracks": (
                    solver.backtracks
                ),
            }

        # =====================================
        # A*
        # =====================================

        if selected_algorithm == "astar":

            solver = AStarSolver(
                self.problem,
                self.checker,
            )

            solution = solver.solve()

            return {
                "algorithm": "A* Search",
                "solution": solution,
                "nodes_explored": (
                    solver.nodes_explored
                ),
            }

        # =====================================
        # GENETIC ALGORITHM
        # =====================================

        if selected_algorithm == "genetic":

            solver = GeneticAlgorithmSolver(
                self.problem,
                self.checker,
            )

            solution = solver.solve()

            return {
                "algorithm": "Genetic Algorithm",
                "solution": solution,
                "best_fitness": (
                    solver.best_fitness
                ),
                "generations": (
                    solver.generations_completed
                ),
            }

        raise ValueError(
            f"Unsupported algorithm: {algorithm}"
        )

    def _select_algorithm(
        self,
        algorithm: str
    ) -> str:
        """
        Select the appropriate algorithm.

        For now, 'auto' uses simple rules.
        """

        algorithm = algorithm.lower()

        if algorithm != "auto":

            return algorithm

        number_of_subjects = (
            len(self.problem.subjects)
        )

        # Small problems:
        # Backtracking is simple and reliable.
        if number_of_subjects <= 5:

            return "backtracking"

        # Medium problems:
        # A* provides heuristic search.
        if number_of_subjects <= 10:

            return "astar"

        # Larger problems:
        # Genetic Algorithm handles large
        # search spaces more efficiently.
        return "genetic"