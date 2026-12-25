from fastapi import FastAPI

app = FastAPI()

print("Q2.")
@app.get("/")
def home():
    return {"message":"Welcome to Sunbeam Course Management System"}


print("Q3.")

courses = [
    {"id":1, "name":"Python", "Duration":"1Month"},
    {"id":2, "name":"ReactJS", "Duration":"1Month"},
    {"id":3, "name":"MySQL", "Duration":"15Days"},
    {"id":4, "name":"FastAPI", "Duration":"1Month"},
    {"id":5, "name":"MERN Stack", "Duration":"3Months"}
]

@app.get("/courses")
def get_courses():
    return courses
    print(courses)

print("Q4.")

faculty = [
    {"id":1, "name":"Amit", "subject":"Python"},
    {"id":2, "name":"Rahul", "subject":"ReactJS"},
    {"id":3, "name":"Sneha", "subject":"MySQL"}
]

@app.get("/faculty")
def get_faculty():
    return faculty
    print(faculty)

schedules = [
    {"id":1, "course": "Python", "time": "09:00 AM"},
    {"id":2, "course": "ReactJS", "time": "11:00 AM"},
    {"id":3, "course": "MySQL", "time": "02:00 PM"},
]

@app.get("/schedules")
def get_schedules():
    return schedules
    print(schedules)