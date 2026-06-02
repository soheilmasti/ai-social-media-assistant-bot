from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.bot.keyboards.inline import goal_keyboard, language_keyboard, persona_keyboard, platform_keyboard
from app.bot.keyboards.reply import dashboard_keyboard
from app.bot.states.auth_states import LoginStates, ProfileStates
from app.core.constants import UserStatus
from app.db.session import async_session_maker
from app.services.user_service import authenticate_user

router = Router()


@router.message(LoginStates.username)
async def login_username(message: Message, state: FSMContext) -> None:
    await state.update_data(login_username=message.text.strip())
    await state.set_state(LoginStates.password)
    await message.answer("Please enter your password.")


@router.message(LoginStates.password)
async def login_password(message: Message, state: FSMContext) -> None:
    data = await state.get_data()
    async with async_session_maker() as session:
        user = await authenticate_user(session, data["login_username"], message.text, message.from_user.id)
    if not user:
        await state.set_state(LoginStates.username)
        await message.answer("Invalid credentials. Please enter your username again.")
        return
    if user.status == UserStatus.EXPIRED.value:
        await state.clear()
        await message.answer("Your access has expired. Please contact the administrator.")
        return
    if user.status == UserStatus.SUSPENDED.value:
        await state.clear()
        await message.answer("Your access is suspended. Please contact the administrator.")
        return
    if not all([user.brand_name, user.industry, user.target_audience, user.default_language, user.default_platform, user.preferred_persona, user.default_goal]):
        await state.set_state(ProfileStates.full_name)
        await message.answer("Login successful. Please complete your profile. What is your full name?")
        return
    await state.clear()
    await message.answer("Login successful.", reply_markup=dashboard_keyboard())


@router.message(F.text == "Edit Profile")
async def edit_profile(message: Message, state: FSMContext) -> None:
    await state.set_state(ProfileStates.full_name)
    await message.answer("What is your full name?")


@router.message(ProfileStates.full_name)
async def profile_full_name(message: Message, state: FSMContext) -> None:
    await state.update_data(full_name=message.text.strip())
    await state.set_state(ProfileStates.brand_name)
    await message.answer("What is your brand name?")


@router.message(ProfileStates.brand_name)
async def profile_brand(message: Message, state: FSMContext) -> None:
    await state.update_data(brand_name=message.text.strip())
    await state.set_state(ProfileStates.industry)
    await message.answer("What industry are you in?")


@router.message(ProfileStates.industry)
async def profile_industry(message: Message, state: FSMContext) -> None:
    await state.update_data(industry=message.text.strip())
    await state.set_state(ProfileStates.target_audience)
    await message.answer("Who is your target audience?")


@router.message(ProfileStates.target_audience)
async def profile_audience(message: Message, state: FSMContext) -> None:
    await state.update_data(target_audience=message.text.strip())
    await state.set_state(ProfileStates.default_language)
    await message.answer("Choose your default language.", reply_markup=language_keyboard())


@router.callback_query(ProfileStates.default_language, F.data.startswith("language:"))
async def profile_language(callback: CallbackQuery, state: FSMContext) -> None:
    await state.update_data(default_language=callback.data.split(":", 1)[1])
    await state.set_state(ProfileStates.default_platform)
    await callback.message.edit_text("Choose your default platform.", reply_markup=platform_keyboard())


@router.callback_query(ProfileStates.default_platform, F.data.startswith("platform:"))
async def profile_platform(callback: CallbackQuery, state: FSMContext) -> None:
    await state.update_data(default_platform=callback.data.split(":", 1)[1])
    await state.set_state(ProfileStates.preferred_persona)
    await callback.message.edit_text("Choose your preferred writing persona.", reply_markup=persona_keyboard())


@router.callback_query(ProfileStates.preferred_persona, F.data.startswith("persona:"))
async def profile_persona(callback: CallbackQuery, state: FSMContext) -> None:
    await state.update_data(preferred_persona=callback.data.split(":", 1)[1])
    await state.set_state(ProfileStates.default_goal)
    await callback.message.edit_text("Choose your default content goal.", reply_markup=goal_keyboard())


@router.callback_query(ProfileStates.default_goal, F.data.startswith("goal:"))
async def profile_goal(callback: CallbackQuery, state: FSMContext) -> None:
    data = await state.get_data()
    data["default_goal"] = callback.data.split(":", 1)[1]
    async with async_session_maker() as session:
        from app.services.user_service import get_user_by_telegram_id

        user = await get_user_by_telegram_id(session, callback.from_user.id)
        if user:
            for key, value in data.items():
                if hasattr(user, key):
                    setattr(user, key, value)
            await session.commit()
    await state.clear()
    await callback.message.answer("Profile saved.", reply_markup=dashboard_keyboard())


@router.message(F.text == "My Profile")
async def my_profile(message: Message, db_user=None) -> None:
    if not db_user:
        await message.answer("Please send /start to log in.")
        return
    await message.answer(
        f"Name: {db_user.full_name or '-'}\n"
        f"Brand: {db_user.brand_name or '-'}\n"
        f"Industry: {db_user.industry or '-'}\n"
        f"Audience: {db_user.target_audience or '-'}\n"
        f"Default language: {db_user.default_language or '-'}\n"
        f"Default platform: {db_user.default_platform or '-'}\n"
        f"Expires: {db_user.expiration_date or '-'}"
    )


@router.message(F.text == "Help")
async def help_message(message: Message) -> None:
    await message.answer("Use Generate Content to create posts. Contact your admin if your access expires.")
