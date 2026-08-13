from pydantic import BaseModel
from typing import List


class Subject(BaseModel):
    id: str
    name: str
    teacher_id: str
    student_count: int


class Teacher(BaseModel):
    id: str
    name: str


class Room(BaseModel):
    id: str
    name: str
    capacity: int


class TimeSlot(BaseModel):
    id: str
    day: str
    period: int


class TimetableProblem(BaseModel):
    subjects: List[Subject]
    teachers: List[Teacher]
    rooms: List[Room]
    time_slots: List[TimeSlot]