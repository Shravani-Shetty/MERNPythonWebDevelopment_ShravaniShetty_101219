# MySQL connectivity

import mysql.connector

from dotenv import load_dotenv

import os

load_dotenv()

def get_connecfrom fastapi import FastAPI

from pydantic import BaseModel

from database import get_connection

app = FastAPI();

class User(BaseModel):
    name: str
    email: str
    role: str

@app.get("/users")
def get_users():
    db = get_connection();
    cursor = db.cursor(dictionary=True)

    cursor.execute("select id, name, email, role from users")

    user = cursor.fetchall()

    return user
tion():
    db = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_APPDB")
    )

    return db