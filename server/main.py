from fastapi import FastAPI, HTTPException, Path

from pathlib import Path as FilePath
from fastapi.responses import FileResponse
from model import user
import json

app = FastAPI()

users = [
    user(id=1, name="rahul", email="rahul@gmail.com", phone=9638527410),
    user(id=2, name="bani", email="bani@gmail.com", phone=8653297410),
]

# -------------------------------------------------------- #
# Greet
@app.get("/")
async def greet():
    return {"message": "Hello from FastAPI"}


# ------------------------------------------------------- #
# This return all student
@app.get("/all-user")
async def all_user():
    return users


# ------------------------------------------------------- #
# This return specific searched student
@app.get("/get-user/{user_id}")
async def get_user(user_id: int):
    for existing_user in users:
        if existing_user.id == user_id:
            return existing_user
    raise HTTPException(status_code=404, detail="User not found")

# raise = immediately stops function and trigger error
# HTTPException tells FastAPI to send a proper HTTP error status with message to client instead of crashing server



# Another method to search a user
@app.get("/get-user-method/{user_id}")
async def get_user(user_id: int = Path(description="The ID of the student you want to view", gt=0)):
    return users[user_id-1]

# gt = greater than   | user enter id greater than 0
# ls = less than 
# ge = greater than or equals to
# le =less than or equal to

# ------------------------------------------------------- #
# To get by name
@app.get("/get-by-name")
def get_user(username: str):
    for user_id in users:
        if user_id.name == username:
            return user_id
    raise HTTPException(status_code=404, detail="User not found")


# -------------------------------------------------------- #

# create user
@app.post("/create-user", status_code=201)
def create_user( new_user: user):
    for existing_user in users:
        if existing_user.id == new_user.id:
            raise HTTPException(status_code=400, detail="User already exists")

    users.append(new_user)
    return new_user


# -------------------------------------------------------- #
# Update user details
@app.put("/update-user/{user_id}", status_code=200)
def update_user(user_id: int, payload: user):
    for existing_user in users:
        if existing_user.id == user_id:
            existing_user.name = payload.name
            existing_user.email = payload.email
            existing_user.phone = payload.phone
            return existing_user

    raise HTTPException(status_code=404, detail="User not found")


# -------------------------------------------------------- #

# delete user details
@app.delete("/delete-user/{user_id}")
def delete_user(user_id: int):
    for existing_user in users:
        if existing_user.id == user_id:
            users.remove(existing_user)

            return "User deleted successfully"
    raise HTTPException(status_code=404, details="User not found")

# ---------------------------------------------------------------------- #

# show students.json data method 1

def data_view():
    with open('students.json', 'r') as f:
        data = json.load(f)

    return data



@app.get("/students")
def students():
    return data_view()



# method 2

File_Path = FilePath("students.json")

@app.get("/get-students")
def get_students():
    if not File_Path.is_file():
        raise HTTPException(status_code=404, detail="File not Found")

    return FileResponse(path=str(File_Path), media_type="application/json")

# ------------------------------------------------------------------------- #

# show students.json data single student

file = FilePath("students.json")

@app.get("/get-student/{id}")
def get_student(id: int):
    if not file.is_file():
        raise HTTPException(status_code=404, detail="file not found..")

    with open(file, 'r') as f:
        student_details = json.load(f)

    for student in student_details:
        if student.get("id") == id:
            return student

    raise HTTPException(status_code=404, detail="Student not found..")

    
    

    