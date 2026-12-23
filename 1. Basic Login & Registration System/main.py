from  fastapi import FastAPI , HTTPException
import json , os

app = FastAPI()

@app.get("/")
def home():
    return {"msg" : 'welcome'}

@app.get("/signup")
def sign_up():
    pass


@app.get("/login")
def log_in():
    pass


@app.put("/users/{users_id}")
def update_user (user_id):
    pass


@app.get("/signin")
def sign_in():
    pass

