from fastapi import FastAPI
from pydantic import BaseModel 
app  = FastAPI(title="Restful API explanation")


class RegistrationDetails(BaseModel):
    first_name: str
    last_name: str
    email: str
    password: str

users = []

@app.get("/users")
def say_hello():
    return users

@app.get("/users/{position}")
def say_hello(position: str):
    return users [position] 

@app.post("/register")
def register_user(reg_details:RegistrationDetails):
    users.append(reg_details)
    return "user registerd successfully"
