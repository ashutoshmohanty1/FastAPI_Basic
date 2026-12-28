from fastapi import FastAPI

from pydantic import BaseModel

# if i want run this then command is 
# `uvicorn student_model:app --reload`

app = FastAPI()

class Student(BaseModel):
    student_name: str
    roll_number: int
    course: str
    age: int
    email: str
    phone: str | None = None

student_details = [
    {
        "student_name": "Ashok",
        "roll_number": 1,
        "course": "React",
        "age": 20,
        "email": "ashok@gmail.com",
        "phone": "9638520147",
        "password": "123456"
    }
]

# it return all
@app.get("/")
def std_dtls():
    return student_details

# -----------------------------------------------

# it return specific details 
@app.get("/",response_model=list[Student])
def std_dtls():
    return student_details

# if you use response_model then it filter 
# and show only specific data

# what is response_model?
# response_model is a FastAPI feature that uses a Pydantic model to:
# 1. Validate response data.
# 2. Control the response structure.
# 3. Filter out unwanted fields.
# 4. Generate accurate API documentation.

# --------------------------------------------------