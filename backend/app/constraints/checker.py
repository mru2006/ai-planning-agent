from typing import Dict, List


class ConstraintChecker:
    """
    Checks whether timetable assignments violate
    hard constraints.
    """

    def __init__(self, problem):
        self.problem = problem

        # Quick lookup dictionaries
        self.subjects = {
            subject.id: subject
            for subject in problem.subjects
        }

        self.teachers = {
            teacher.id: teacher
            for teacher in problem.teachers
        }

        self.rooms = {
            room.id: room
            for room in problem.rooms
        }

        self.time_slots = {
            slot.id: slot
            for slot in problem.time_slots
        }

    def check_assignment(
        self,
        assignment: Dict,
        current_schedule: List[Dict]
    ) -> List[str]:
        """
        Check whether a new assignment violates
        any hard constraints.

        Returns a list of violations.
        """

        violations = []

        subject_id = assignment["subject_id"]
        teacher_id = assignment["teacher_id"]
        room_id = assignment["room_id"]
        time_slot_id = assignment["time_slot_id"]

        # -----------------------------------------
        # 1. Check that referenced objects exist
        # -----------------------------------------

        if subject_id not in self.subjects:
            violations.append(
                f"Unknown subject: {subject_id}"
            )

        if teacher_id not in self.teachers:
            violations.append(
                f"Unknown teacher: {teacher_id}"
            )

        if room_id not in self.rooms:
            violations.append(
                f"Unknown room: {room_id}"
            )

        if time_slot_id not in self.time_slots:
            violations.append(
                f"Unknown time slot: {time_slot_id}"
            )

        # Stop if references are invalid
        if violations:
            return violations

        subject = self.subjects[subject_id]
        room = self.rooms[room_id]

        # -----------------------------------------
        # 2. Teacher-subject consistency
        # -----------------------------------------

        if subject.teacher_id != teacher_id:
            violations.append(
                f"Teacher {teacher_id} is not assigned "
                f"to subject {subject_id}"
            )

        # -----------------------------------------
        # 3. Room capacity
        # -----------------------------------------

        if room.capacity < subject.student_count:
            violations.append(
                f"Room {room_id} capacity ({room.capacity}) "
                f"is insufficient for {subject.student_count} students"
            )

        # -----------------------------------------
        # 4. Teacher time conflict
        # -----------------------------------------

        for existing in current_schedule:

            if (
                existing["teacher_id"] == teacher_id
                and existing["time_slot_id"] == time_slot_id
            ):
                violations.append(
                    f"Teacher {teacher_id} already has a class "
                    f"at time slot {time_slot_id}"
                )

        # -----------------------------------------
        # 5. Room time conflict
        # -----------------------------------------

        for existing in current_schedule:

            if (
                existing["room_id"] == room_id
                and existing["time_slot_id"] == time_slot_id
            ):
                violations.append(
                    f"Room {room_id} is already occupied "
                    f"at time slot {time_slot_id}"
                )

        return violations

    def is_valid(
        self,
        assignment: Dict,
        current_schedule: List[Dict]
    ) -> bool:
        """
        Returns True if the assignment violates
        no hard constraints.
        """

        return len(
            self.check_assignment(
                assignment,
                current_schedule
            )
        ) == 0