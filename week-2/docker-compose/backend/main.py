from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hey there! Welcome to the FastAPI application."}
