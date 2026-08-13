from typing import Dict, List, Optional


class BacktrackingSolver:
    """
    Solves the timetable problem using
    backtracking search with MRV heuristic.
    """

    def __init__(self, problem, constraint_checker):
        self.problem = problem
        self.checker = constraint_checker

        self.nodes_explored = 0
        self.backtracks = 0

    def solve(self) -> Optional[List[Dict]]:
        """
        Start the backtracking search.
        """

        self.nodes_explored = 0
        self.backtracks = 0

        schedule = []

        result = self._backtrack(schedule)

        return result

    def _backtrack(
        self,
        schedule: List[Dict]
    ) -> Optional[List[Dict]]:

        self.nodes_explored += 1

        # Goal test
        if len(schedule) == len(self.problem.subjects):
            return schedule.copy()

        # Select the next subject using MRV
        subject = self._select_unassigned_subject(schedule)

        if subject is None:
            return None

        # Try every possible assignment
        for teacher_id in [subject.teacher_id]:

            for room in self.problem.rooms:

                for time_slot in self.problem.time_slots:

                    assignment = {
                        "subject_id": subject.id,
                        "teacher_id": teacher_id,
                        "room_id": room.id,
                        "time_slot_id": time_slot.id,
                    }

                    # Check constraints
                    if self.checker.is_valid(
                        assignment,
                        schedule
                    ):

                        schedule.append(assignment)

                        result = self._backtrack(schedule)

                        if result is not None:
                            return result

                        # Backtrack
                        schedule.pop()
                        self.backtracks += 1

        return None

    def _select_unassigned_subject(
        self,
        schedule: List[Dict]
    ):
        """
        MRV heuristic:

        Select the unassigned subject with the
        fewest currently available legal assignments.
        """

        assigned_subjects = {
            assignment["subject_id"]
            for assignment in schedule
        }

        unassigned_subjects = [
            subject
            for subject in self.problem.subjects
            if subject.id not in assigned_subjects
        ]

        if not unassigned_subjects:
            return None

        best_subject = None
        smallest_domain = float("inf")

        for subject in unassigned_subjects:

            legal_assignments = 0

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
                        legal_assignments += 1

            if legal_assignments < smallest_domain:

                smallest_domain = legal_assignments
                best_subject = subject

        return best_subject