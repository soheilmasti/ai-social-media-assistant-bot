from enum import StrEnum


class UserStatus(StrEnum):
    ACTIVE = "active"
    EXPIRED = "expired"
    SUSPENDED = "suspended"


class InputType(StrEnum):
    TEXT = "text"
    VOICE = "voice"


PLATFORMS = ["LinkedIn", "Instagram", "Facebook", "Telegram", "All Platforms"]
LANGUAGES = {
    "Persian": "Persian",
    "English": "English",
    "Spanish": "Spanish",
    "French": "French",
    "German": "German",
    "Arabic": "Arabic",
}
GOALS = [
    "Personal Branding",
    "Lead Generation",
    "Education",
    "Sales",
    "Project Showcase",
    "Community Building",
]
PERSONAS = ["Professor", "CEO", "Startup Founder", "Architect", "Football Coach", "Journalist"]

IMAGE_SIZES = {
    "Instagram Post": (1080, 1350),
    "Instagram Square": (1080, 1080),
    "Instagram Story": (1080, 1920),
    "Facebook Post": (1200, 630),
    "LinkedIn Post": (1200, 627),
    "Telegram": (1280, 720),
}

PLATFORM_IMAGE_FORMATS = {
    "Instagram": ["Instagram Post", "Instagram Square", "Instagram Story"],
    "Facebook": ["Facebook Post"],
    "LinkedIn": ["LinkedIn Post"],
    "Telegram": ["Telegram"],
    "All Platforms": list(IMAGE_SIZES.keys()),
}
