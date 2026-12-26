
from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

app = FastAPI()


class Courses(BaseModel):
    course_name: str
    duration: str
    fees: float
    category: str
    status: str


@app.get("/courses")
def get_courses():

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT id, course_name, duration, fees, category, status FROM courses")

    courses = cursor.fetchall()

    cursor.close()
    db.close()

    return courses


@app.get("/active-courses")
def get_active_courses():

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE status='ACTIVE'")

    courses = cursor.fetchall()

    cursor.close()
    db.close()

    return courses


@app.get("/inactive-courses")
def get_inactive_courses():

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE status='INACTIVE'")

    courses = cursor.fetchall()

    cursor.close()
    db.close()

    return courses


@app.get("/internship-courses")
def get_internship_courses():

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE category='INTERNSHIP'")

    courses = cursor.fetchall()

    cursor.close()
    db.close()

    return courses


@app.get("/affordable-courses")
def get_affordable_courses():

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses WHERE fees < 10000")

    courses = cursor.fetchall()

    cursor.close()
    db.close()

    return courses


@app.get("/course-names")
def get_course_names():

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT course_name, duration FROM courses")

    courses = cursor.fetchall()

    cursor.close()
    db.close()

    return courses


@app.get("/sorted-courses")
def get_sorted_courses():

    db = get_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM courses ORDER BY fees ASC")

    courses = cursor.fetchall()

    cursor.close()
    db.close()

    return courses
