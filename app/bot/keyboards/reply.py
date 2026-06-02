from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


def dashboard_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Generate Content"), KeyboardButton(text="My Profile")],
            [KeyboardButton(text="Edit Profile"), KeyboardButton(text="History")],
            [KeyboardButton(text="Help")],
        ],
        resize_keyboard=True,
    )


def admin_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Create User"), KeyboardButton(text="List Users")],
            [KeyboardButton(text="Extend User Access"), KeyboardButton(text="Suspend User")],
            [KeyboardButton(text="Activate User"), KeyboardButton(text="Delete User")],
            [KeyboardButton(text="View Stats")],
        ],
        resize_keyboard=True,
    )
