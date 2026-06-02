import asyncio
import json
import re
from dataclasses import dataclass
from typing import Any

import google.generativeai as genai

from app.core.config import get_settings
from app.db.models import User
from app.prompts.social_media_system_prompt import SOCIAL_MEDIA_SYSTEM_PROMPT


@dataclass
class GeneratedContent:
    title: str
    post: str
    cta: str
    hashtags: list[str]


def _extract_json(text: str) -> dict[str, Any]:
    match = re.search(r"\{.*\}", text, re.DOTALL)
    payload = match.group(0) if match else text
    return json.loads(payload)


class GeminiService:
    def __init__(self, model_name: str = "gemini-1.5-flash") -> None:
        self.model_name = model_name
        genai.configure(api_key=get_settings().gemini_api_key)
        self.model = genai.GenerativeModel(model_name)

    async def generate(
        self,
        user: User,
        text: str,
        platform: str,
        language: str,
        goal: str,
        persona: str,
    ) -> GeneratedContent:
        prompt = self._build_prompt(user, text, platform, language, goal, persona)
        response = await asyncio.to_thread(self.model.generate_content, prompt)
        data = _extract_json(response.text)
        return GeneratedContent(
            title=str(data.get("title", "")),
            post=str(data.get("post", "")),
            cta=str(data.get("cta", "")),
            hashtags=list(data.get("hashtags", [])),
        )

    async def revise(self, previous_output: str, requested_change: str, language: str) -> GeneratedContent:
        prompt = (
            f"{SOCIAL_MEDIA_SYSTEM_PROMPT}\n\n"
            f"Revise the following content. Requested change: {requested_change}.\n"
            f"Keep the response in {language} and return only the required JSON schema.\n\n"
            f"Previous output:\n{previous_output}"
        )
        response = await asyncio.to_thread(self.model.generate_content, prompt)
        data = _extract_json(response.text)
        return GeneratedContent(
            title=str(data.get("title", "")),
            post=str(data.get("post", "")),
            cta=str(data.get("cta", "")),
            hashtags=list(data.get("hashtags", [])),
        )

    def _build_prompt(self, user: User, text: str, platform: str, language: str, goal: str, persona: str) -> str:
        return (
            f"{SOCIAL_MEDIA_SYSTEM_PROMPT}\n\n"
            "User brand memory:\n"
            f"Full name: {user.full_name or ''}\n"
            f"Brand name: {user.brand_name or ''}\n"
            f"Industry: {user.industry or ''}\n"
            f"Target audience: {user.target_audience or ''}\n\n"
            "Generation request:\n"
            f"Platform: {platform}\n"
            f"Language: {language}\n"
            f"Goal: {goal}\n"
            f"Persona: {persona}\n"
            f"Original idea:\n{text}\n"
        )
