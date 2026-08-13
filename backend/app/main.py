from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

from app.models.problem import (
    Subject,
    Teacher,
    Room,
    TimeSlot,
    TimetableProblem,
)

from app.agents.planning_agent import PlanningAgent


app = FastAPI(
    title="AI Planning Agent",
    description="AI-based timetable planning system",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# REQUEST MODELS
# ==========================================


class SubjectInput(BaseModel):

    id: str
    name: str
    teacher_id: str
    student_count: int


class TeacherInput(BaseModel):

    id: str
    name: str


class RoomInput(BaseModel):

    id: str
    name: str
    capacity: int


class TimeSlotInput(BaseModel):

    id: str
    day: str
    period: int


class PlanningRequest(BaseModel):

    subjects: List[SubjectInput]
    teachers: List[TeacherInput]
    rooms: List[RoomInput]
    time_slots: List[TimeSlotInput]

    algorithm: str = "auto"


# ==========================================
# BASIC ROUTE
# ==========================================


@app.get("/")
def root():

    return {
        "message": "AI Planning Agent is running",
        "status": "online",
    }


# ==========================================
# HEALTH CHECK
# ==========================================


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# ==========================================
# PLANNING ENDPOINT
# ==========================================


@app.post("/api/plan")
def create_plan(request: PlanningRequest):

    try:

        # Convert API data into our internal models

        subjects = [
            Subject(
                id=s.id,
                name=s.name,
                teacher_id=s.teacher_id,
                student_count=s.student_count,
            )
            for s in request.subjects
        ]

        teachers = [
            Teacher(
                id=t.id,
                name=t.name,
            )
            for t in request.teachers
        ]

        rooms = [
            Room(
                id=r.id,
                name=r.name,
                capacity=r.capacity,
            )
            for r in request.rooms
        ]

        time_slots = [
            TimeSlot(
                id=t.id,
                day=t.day,
                period=t.period,
            )
            for t in request.time_slots
        ]

        # Create planning problem

        problem = TimetableProblem(
            subjects=subjects,
            teachers=teachers,
            rooms=rooms,
            time_slots=time_slots,
        )

        # Create AI agent

        agent = PlanningAgent(problem)

        # Solve

        result = agent.solve(
            algorithm=request.algorithm
        )

        return {
            "success": True,
            "algorithm": result["algorithm"],
            "solution": result["solution"],
            "statistics": {
                key: value
                for key, value in result.items()
                if key not in [
                    "algorithm",
                    "solution",
                ]
            },
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )