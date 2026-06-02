from fastapi import FastAPI

from app.api.routes import admin, health, users

app = FastAPI(title="AI Social Media Assistant Bot API")
app.include_router(health.router)
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])
