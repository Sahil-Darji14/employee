from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Employee API is running"}


@app.get("/tasks/filter")
def filter_tasks():
    return {
        "message": "Task filter feature added successfully"
    }