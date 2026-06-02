from pydantic import BaseModel, Field
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_session
from app.services.analytics_service import get_admin_stats
from app.services.user_service import create_user, list_users

router = APIRouter()


class CreateUserRequest(BaseModel):
    username: str
    password: str = Field(min_length=8)
    full_name: str
    access_days: int = Field(gt=0)


@router.get("/stats")
async def stats(session: AsyncSession = Depends(get_session)) -> dict[str, int]:
    return await get_admin_stats(session)


@router.get("/users")
async def users(session: AsyncSession = Depends(get_session)) -> list[dict]:
    rows = await list_users(session)
    return [
        {
            "id": user.id,
            "username": user.username,
            "status": user.status,
            "expiration_date": user.expiration_date,
        }
        for user in rows
    ]


@router.post("/users")
async def create_user_endpoint(payload: CreateUserRequest, session: AsyncSession = Depends(get_session)) -> dict:
    user = await create_user(session, payload.username, payload.password, payload.full_name, payload.access_days)
    return {"id": user.id, "username": user.username, "status": user.status}
