from fastapi import FastAPI
from pydantic import BaseModel
from database import get_connection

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
            return user


@app.get("/users/{id}")
def get_users(id: int):
    with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
           sql = "select id, name, email, role from users where id = %s"
           cursor.execute(sql,(id,))
           user = cursor.fetchone()
           return user


@app.post("/users")
def add_users(user: User):
   with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
            sql = "Insert into users (name,email,role) values (%s,%s,%s)"
            values = (user.name, user.email, user.role)
            cursor.execute(sql, values)
            db.commit()
            return{
                "message": "User added successfully"
            }

    


@app.put("/users/{id}")
def update_user(id: int, user: User):
    with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
            sql = "Update users SET name =%s, email =%s, role=%s where id =%s"
            values = (user.name, user.email, user.role, id)
            cursor.execute(sql,values)
            db.commit()
            return{
                "message": "User updated successfully"
            }


@app.delete("/users/{id}")
def delete_user(id: int):
   with get_connection() as db:
        with db.cursor(dictionary=True) as cursor:
            sql = "Delete from users where id =%s"
            cursor.execute(sql,(id,))
            db.commit()
            return{
                "message":"User deleted successfully"
            }

