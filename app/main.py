from fastapi import FastAPI
from app.routes import router as user_router   # ini kalau file routes.py ada di users_api/app/

app = FastAPI(title="Users CRUD API")

app.include_router(user_router, prefix="/users", tags=["users"])

@app.get("/")
def root():
    return {"message": "Users API is running 🚀"}