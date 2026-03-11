from fastapi import FastAPI

app = FastAPI()

courses = [
    {"id": "1", "title": "Big Data", "description": "Introduction to Big Data"},
    {"id": "2", "title": "Machine Learning", "description": "Basics of ML"}
]

@app.get("/")
def home():
    return {"message": "Course Service Running"}

@app.get("/courses")
def get_courses():
    return courses

@app.get("/courses/{course_id}")
def get_course(course_id: str):
    for course in courses:
        if course["id"] == course_id:
            return course
    return {"error": "Course not found"}


