from fastapi import FastAPI

app = FastAPI(
    title="AI Planning Agent",
    description="AI-based timetable planning and optimization system",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "AI Planning Agent API is running",
        "status": "ok",
    }