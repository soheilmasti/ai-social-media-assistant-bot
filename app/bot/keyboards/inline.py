from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.core.constants import GOALS, LANGUAGES, PERSONAS, PLATFORMS


def choice_keyboard(prefix: str, values: list[str]) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=value, callback_data=f"{prefix}:{value}")]
            for value in values
        ]
    )


def platform_keyboard() -> InlineKeyboardMarkup:
    return choice_keyboard("platform", PLATFORMS)


def language_keyboard() -> InlineKeyboardMarkup:
    labels = {
        "Persian": "🇮🇷 Persian",
        "English": "🇬🇧 English",
        "Spanish": "🇪🇸 Spanish",
        "French": "🇫🇷 French",
        "German": "🇩🇪 German",
        "Arabic": "🇸🇦 Arabic",
    }
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=label, callback_data=f"language:{value}")]
            for value, label in labels.items()
        ]
    )


def goal_keyboard() -> InlineKeyboardMarkup:
    return choice_keyboard("goal", GOALS)


def persona_keyboard() -> InlineKeyboardMarkup:
    return choice_keyboard("persona", PERSONAS)


def revision_keyboard() -> InlineKeyboardMarkup:
    values = [
        "Make Shorter",
        "Make Longer",
        "More Professional",
        "More Human",
        "More Sales Oriented",
        "More Educational",
        "Rewrite",
    ]
    rows = [[InlineKeyboardButton(text=value, callback_data=f"revise:{value}")] for value in values]
    rows.append([InlineKeyboardButton(text="Continue", callback_data="image_prompt")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def image_prompt_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Upload Image", callback_data="upload_image")],
            [InlineKeyboardButton(text="Skip Image", callback_data="skip_image")],
        ]
    )


def another_platform_keyboard() -> InlineKeyboardMarkup:
    rows = [[InlineKeyboardButton(text=value, callback_data=f"again:{value}")] for value in PLATFORMS]
    rows.append([InlineKeyboardButton(text="Finish", callback_data="finish")])
    return InlineKeyboardMarkup(inline_keyboard=rows)
