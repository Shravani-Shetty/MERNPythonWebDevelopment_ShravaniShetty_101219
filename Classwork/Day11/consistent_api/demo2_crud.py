from fastapi import FastAPI
from fastapi import Request
from pydantic import BaseModel
from database import get_connection
from dotenv import load_dotenv
import os
from utils import success, error
import uvicorn

app=FastAPI();

class User(BaseModel):
    name: str
    email: str
    role: str

@app.get("/users")
def get_users():
    with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
            sql = "select id, name, email, role from users"
            cursor.execute(sql)
            user = cursor.fetchall()
            if users:
                return success(users)
            else:
                return error("User not found")

@app.get("/users/{id}")
def get_users(id: int):
    with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
           sql = "select id, name, email, role from users where id = %s"
           cursor.execute(sql,(id,))
           user = cursor.fetchone()
            if users:
                 return success(users)
            else:
                return error("User not found")


@app.post("/users")
def add_users(user: User):
   with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
            sql = "Insert into users (name,email,role) values (%s,%s,%s)"
            values = (user.name, user.email, user.role)
            cursor.execute(sql, values)
            db.commit()

            if cursor.rowcount == 1:
                return success(users)
            else:
                return error("User not found")

    


@app.put("/users/{id}")
def update_user(id: int, user: User):
    with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
            sql = "Update users SET name =%s, email =%s, role=%s where id =%s"
            values = (user.name, user.email, user.role, id)
            cursor.execute(sql,values)
            db.commit()
            if cursor.rowcount == 1:
                return success(users)
            else:
                return error("User not found")


@app.delete("/users/{id}")
def delete_user(id: int):
   with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
            sql = "Delete from users where id =%s"
            cursor.execute(sql,(id,))
            db.commit()
            if cursor.rowcount == 1:
                return success(users)
            else:
                return error("User not found")

if __name__ == "__main__":
    uvicorn.run("demo1:app", 
    port=int(os.getenv("PORT", 5000)), 
    reload=True)