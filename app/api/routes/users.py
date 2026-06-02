from pydantic import BaseModel
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_session
from app.services.content_service import get_history
from app.services.user_service import get_user_by_username

router = APIRouter()


class UserSummary(BaseModel):
    id: int
    username: str
    full_name: str | None
    status: str


@router.get("/{username}", response_model=UserSummary)
async def read_user(username: str, session: AsyncSession = Depends(get_session)) -> UserSummary:
    user = await get_user_by_username(session, username)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return UserSummary(id=user.id, username=user.username, full_name=user.full_name, status=user.status)


@router.get("/{user_id}/history")
async def read_history(user_id: int, session: AsyncSession = Depends(get_session)) -> list[dict]:
    items = await get_history(session, user_id)
    return [
        {
            "id": item.id,
            "platform": item.platform,
            "language": item.language,
            "title": item.generated_title,
            "created_at": item.created_at,
        }
        for item in items
    ]
