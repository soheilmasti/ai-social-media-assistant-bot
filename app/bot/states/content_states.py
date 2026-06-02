from aiogram.fsm.state import State, StatesGroup


class ContentStates(StatesGroup):
    platform = State()
    language = State()
    goal = State()
    persona = State()
    waiting_input = State()
    revision = State()
    image_prompt = State()
    waiting_image = State()
