from aiogram.fsm.state import State, StatesGroup


class AdminCreateUserStates(StatesGroup):
    username = State()
    password = State()
    full_name = State()
    access_days = State()


class AdminUserActionStates(StatesGroup):
    user_id = State()
    days = State()
