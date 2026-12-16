from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import pandas as pd
from src.recommender import recommend_courses
from src.roadmap import build_roadmap

app = FastAPI(title="EduPath AI API", version="1.0")
courses = pd.read_csv("data/courses.csv")
class StudentProfile(BaseModel):
    education_level: str
    stream: str = "Any"
    marks: float = Field(ge=0, le=100)
    interests: list[str] = []
    budget: float = Field(ge=0)
    state: str = "Either"
@app.get("/")
def home(): return {"name":"EduPath AI API","docs":"/docs"}
@app.get("/courses")
def get_courses(): return courses.to_dict(orient="records")
@app.post("/recommendations")
def get_recommendations(profile: StudentProfile):
    return recommend_courses(profile.model_dump(),courses).to_dict(orient="records")
@app.get("/roadmap/{course_id}")
def roadmap(course_id: str):
    row = courses[courses.course_id == course_id]
    if row.empty: raise HTTPException(status_code=404,detail="Course not found")
    course = row.iloc[0].to_dict()
    return {"course":course["course_name"],"steps":build_roadmap(course)}
