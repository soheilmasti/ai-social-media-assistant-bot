from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.bot.keyboards.reply import dashboard_keyboard
from app.bot.states.auth_states import LoginStates, ProfileStates
from app.core.constants import UserStatus
from app.db.models import User
from app.services.user_service import profile_is_complete

router = Router()


async def show_dashboard(message: Message) -> None:
    await message.answer("Dashboard", reply_markup=dashboard_keyboard())


@router.message(CommandStart())
async def start(message: Message, state: FSMContext, db_user: User | None = None) -> None:
    await state.clear()
    if db_user:
        if db_user.status == UserStatus.SUSPENDED.value:
            await message.answer("Your access is suspended. Please contact the administrator.")
            return
        if db_user.status == UserStatus.EXPIRED.value:
            await message.answer("Your access has expired. Please contact the administrator.")
            return
        if not await profile_is_complete(db_user):
            await state.set_state(ProfileStates.full_name)
            await message.answer("Welcome. Please complete your profile. What is your full name?")
            return
        await show_dashboard(message)
        return
    await state.set_state(LoginStates.username)
    await message.answer("Welcome. Please enter your username.")
