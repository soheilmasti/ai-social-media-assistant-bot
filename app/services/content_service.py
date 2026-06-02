import json

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import ApiUsage, ContentGeneration, User
from app.services.gemini_service import GeneratedContent


def format_generated_content(content: GeneratedContent) -> str:
    hashtags = " ".join(content.hashtags)
    return f"{content.title}\n\n{content.post}\n\nCTA: {content.cta}\n\n{hashtags}".strip()


async def save_generation(
    session: AsyncSession,
    user: User,
    platform: str,
    language: str,
    goal: str,
    persona: str,
    input_type: str,
    original_text: str,
    content: GeneratedContent,
) -> ContentGeneration:
    generation = ContentGeneration(
        user_id=user.id,
        platform=platform,
        language=language,
        goal=goal,
        persona=persona,
        input_type=input_type,
        original_text=original_text,
        generated_title=content.title,
        generated_post=content.post,
        generated_cta=content.cta,
        generated_hashtags=json.dumps(content.hashtags, ensure_ascii=False),
    )
    session.add(generation)
    session.add(ApiUsage(user_id=user.id, provider="gemini", model="gemini-1.5-flash", request_type="content_generation"))
    await session.commit()
    await session.refresh(generation)
    return generation


async def get_history(session: AsyncSession, user_id: int, limit: int = 50) -> list[ContentGeneration]:
    result = await session.execute(
        select(ContentGeneration)
        .where(ContentGeneration.user_id == user_id)
        .order_by(ContentGeneration.created_at.desc())
        .limit(limit)
    )
    return list(result.scalars().all())
