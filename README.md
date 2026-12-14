# FastAPI Basic - My CRUD Notes

This is a learning project for understanding how to use FastAPI.
It demonstrates how to get, create, update, and delete data.

The data is stored in a Python list, so it resets after the server restarts.

## Run the Project

```powershell
cd server
.venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

Open API documentation:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Basic Files

```text
server/
|-- main.py  -> API routes
`-- model.py -> Pydantic data structure
```

## Define Data Model

`model.py` defines the structure of one user:

```python
class user(BaseModel):
    id: int
    name: str
    email: str
    phone: int
```

## 1. GET - Read Data

### Greeting route

```python
@app.get("/")
def greet():
    return {"message": "Hello from FastAPI"}
```

URL:

```text
GET http://127.0.0.1:8000/
```

### Get all users

```python
@app.get("/all-user")
def all_user():
    return users
```

URL:

```text
GET http://127.0.0.1:8000/all-user
```

### Get one user by ID

```python
@app.get("/get-user/{user_id}")
def get_user(user_id: int):
    for existing_user in users:
        if existing_user.id == user_id:
            return existing_user

    raise HTTPException(status_code=404, detail="User not found")
```

URL:

```text
GET http://127.0.0.1:8000/get-user/1
```

The value `1` replaces `{user_id}`.

### Get one user by name

URL:

```text
GET http://127.0.0.1:8000/get-by-name?username=rahul
```

Here, `username` is a query parameter.

## 2. POST - Create Data

POST is used to add a new user.

```python
@app.post("/create-user", status_code=201)
def create_user(new_user: user):
    for existing_user in users:
        if existing_user.id == new_user.id:
            raise HTTPException(status_code=400, detail="User already exists")

    users.append(new_user)
    return new_user
```

URL:

```text
POST http://127.0.0.1:8000/create-user
```

JSON body:

```json
{
  "id": 3,
  "name": "Alex",
  "email": "alex@gmail.com",
  "phone": 9876543210
}
```

In Swagger, open `/create-user`, click **Try it out**, enter the JSON body,
and click **Execute**.

## 3. PUT - Update Data

PUT is used to update an existing user.

```python
@app.put("/update-user/{user_id}")
def update_user(user_id: int, payload: user):
    for existing_user in users:
        if existing_user.id == user_id:
            existing_user.name = payload.name
            existing_user.email = payload.email
            existing_user.phone = payload.phone
            return existing_user

    raise HTTPException(status_code=404, detail="User not found")
```

URL:

```text
PUT http://127.0.0.1:8000/update-user/1
```

JSON body:

```json
{
  "id": 1,
  "name": "Rahul Sharma",
  "email": "rahul.new@gmail.com",
  "phone": 9638527411
}
```

## 4. DELETE - Remove Data

DELETE is used to remove a user.

```python
@app.delete("/delete-user/{user_id}")
def delete_user(user_id: int):
    for existing_user in users:
        if existing_user.id == user_id:
            users.remove(existing_user)
            return "User deleted successfully"

    raise HTTPException(status_code=404, detail="User not found")
```

URL:

```text
DELETE http://127.0.0.1:8000/delete-user/1
```

## Basic CRUD Summary

| HTTP Method | Purpose | Example |
| --- | --- | --- |
| `GET` | Read data | Get all users or one user |
| `POST` | Create data | Add a new user |
| `PUT` | Update data | Change an existing user's details |
| `DELETE` | Remove data | Delete a user |

## Important FastAPI Ideas

- `@app.get()` handles GET requests
- `@app.post()` handles POST requests
- `@app.put()` handles PUT requests
- `@app.delete()` handles DELETE requests
- `{user_id}` is a path parameter
- `?username=rahul` is a query parameter
- `BaseModel` checks and defines request data
- `HTTPException` sends an error such as `404` or `400`
- `status_code=201` means a resource was created
