from fastapi import FastAPI
from app.routers import user

app = FastAPI(
    title="User Management API",
    description="Professional FastAPI project for managing users",
    version="1.0.0"
)

app.include_router(user.router)

@app.get("/")
def root():
    return {"message": "User API is running 🚀"}
