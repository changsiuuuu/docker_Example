#src/main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "hello, fastapi!"}

@app.get("/fortune")
def read_fortune():
    return {"message": "꽝"}