#First FastAPI project
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/hello2")
def read_hello2():
    return {"Hello": "World from again"}