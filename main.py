from fastapi import FastAPI
from routes.leave_routes import router

app = FastAPI(
    title="Employee Leave Request API"
)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Leave API is running"}