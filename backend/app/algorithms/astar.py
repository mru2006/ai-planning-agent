import heapq
from typing import Dict, List, Optional


class AStarSolver:
    """
    Solves the timetable problem using A* search.
    """

    def __init__(self, problem, constraint_checker):
        self.problem = problem
        self.checker = constraint_checker

        self.nodes_explored = 0

    def solve(self) -> Optional[List[Dict]]:
        """
        Start A* search.
        """

        self.nodes_explored = 0

        initial_schedule = []

        # Priority queue:
        # (f_score, counter, schedule)
        queue = []

        counter = 0

        initial_f = self._heuristic(initial_schedule)

        heapq.heappush(
            queue,
            (
                initial_f,
                counter,
                initial_schedule
            )
        )

        while queue:

            f_score, _, schedule = heapq.heappop(queue)

            self.nodes_explored += 1

            # Goal test
            if len(schedule) == len(self.problem.subjects):
                return schedule

            subject = self._select_unassigned_subject(
                schedule
            )

            if subject is None:
                continue

            for room in self.problem.rooms:

                for time_slot in self.problem.time_slots:

                    assignment = {
                        "subject_id": subject.id,
                        "teacher_id": subject.teacher_id,
                        "room_id": room.id,
                        "time_slot_id": time_slot.id,
                    }

                    if self.checker.is_valid(
                        assignment,
                        schedule
                    ):

                        new_schedule = (
                            schedule.copy()
                        )

                        new_schedule.append(
                            assignment
                        )

                        g_score = len(new_schedule)

                        h_score = self._heuristic(
                            new_schedule
                        )

                        new_f_score = (
                            g_score + h_score
                        )

                        counter += 1

                        heapq.heappush(
                            queue,
                            (
                                new_f_score,
                                counter,
                                new_schedule
                            )
                        )

        return None

    def _heuristic(
        self,
        schedule: List[Dict]
    ) -> int:
        """
        Estimate remaining work.

        Number of subjects that still need
        to be assigned.
        """

        remaining = (
            len(self.problem.subjects)
            - len(schedule)
        )

        return remaining

    def _select_unassigned_subject(
        self,
        schedule: List[Dict]
    ):
        """
        Select the first unassigned subject.
        """

        assigned_subjects = {
            assignment["subject_id"]
            for assignment in schedule
        }

        for subject in self.problem.subjects:

            if subject.id not in assigned_subjects:
                return subject

        return None