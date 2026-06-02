from aiogram.fsm.state import State, StatesGroup


class LoginStates(StatesGroup):
    username = State()
    password = State()


class ProfileStates(StatesGroup):
    full_name = State()
    brand_name = State()
    industry = State()
    target_audience = State()
    default_language = State()
    default_platform = State()
    preferred_persona = State()
    default_goal = State()
