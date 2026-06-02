from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.bot.keyboards.reply import admin_keyboard
from app.bot.states.admin_states import AdminCreateUserStates, AdminUserActionStates
from app.core.config import get_settings
from app.core.constants import UserStatus
from app.db.session import async_session_maker
from app.services.analytics_service import get_admin_stats
from app.services.user_service import create_user, delete_user, extend_access, list_users, update_user_status
from app.utils.validators import parse_positive_int

router = Router()


def is_admin(telegram_id: int) -> bool:
    return telegram_id in get_settings().admin_id_set


async def require_admin(message: Message) -> bool:
    if not is_admin(message.from_user.id):
        await message.answer("Admin access required.")
        return False
    return True


@router.message(Command("admin"))
async def admin_panel(message: Message) -> None:
    if await require_admin(message):
        await message.answer("Admin panel", reply_markup=admin_keyboard())


@router.message(F.text == "Create User")
async def admin_create_user(message: Message, state: FSMContext) -> None:
    if not await require_admin(message):
        return
    await state.set_state(AdminCreateUserStates.username)
    await message.answer("Enter username.")


@router.message(AdminCreateUserStates.username)
async def admin_create_username(message: Message, state: FSMContext) -> None:
    await state.update_data(username=message.text.strip())
    await state.set_state(AdminCreateUserStates.password)
    await message.answer("Enter password.")


@router.message(AdminCreateUserStates.password)
async def admin_create_password(message: Message, state: FSMContext) -> None:
    await state.update_data(password=message.text)
    await state.set_state(AdminCreateUserStates.full_name)
    await message.answer("Enter full name.")


@router.message(AdminCreateUserStates.full_name)
async def admin_create_full_name(message: Message, state: FSMContext) -> None:
    await state.update_data(full_name=message.text.strip())
    await state.set_state(AdminCreateUserStates.access_days)
    await message.answer("Enter access duration in days.")


@router.message(AdminCreateUserStates.access_days)
async def admin_create_days(message: Message, state: FSMContext) -> None:
    try:
        days = parse_positive_int(message.text, "Access duration")
    except ValueError as exc:
        await message.answer(str(exc))
        return
    data = await state.get_data()
    async with async_session_maker() as session:
        user = await create_user(session, data["username"], data["password"], data["full_name"], days)
    await state.clear()
    await message.answer(f"User created: #{user.id} {user.username}", reply_markup=admin_keyboard())


@router.message(F.text == "List Users")
async def admin_list_users(message: Message) -> None:
    if not await require_admin(message):
        return
    async with async_session_maker() as session:
        users = await list_users(session)
    if not users:
        await message.answer("No users.")
        return
    await message.answer("\n".join(f"#{u.id} {u.username} {u.status} expires={u.expiration_date}" for u in users[:50]))


async def ask_user_id(message: Message, state: FSMContext, action: str) -> None:
    if not await require_admin(message):
        return
    await state.update_data(admin_action=action)
    await state.set_state(AdminUserActionStates.user_id)
    await message.answer("Enter user ID.")


@router.message(F.text == "Extend User Access")
async def admin_extend(message: Message, state: FSMContext) -> None:
    await ask_user_id(message, state, "extend")


@router.message(F.text == "Suspend User")
async def admin_suspend(message: Message, state: FSMContext) -> None:
    await ask_user_id(message, state, "suspend")


@router.message(F.text == "Activate User")
async def admin_activate(message: Message, state: FSMContext) -> None:
    await ask_user_id(message, state, "activate")


@router.message(F.text == "Delete User")
async def admin_delete(message: Message, state: FSMContext) -> None:
    await ask_user_id(message, state, "delete")


@router.message(AdminUserActionStates.user_id)
async def admin_user_id(message: Message, state: FSMContext) -> None:
    try:
        user_id = parse_positive_int(message.text, "User ID")
    except ValueError as exc:
        await message.answer(str(exc))
        return
    data = await state.get_data()
    action = data["admin_action"]
    if action == "extend":
        await state.update_data(user_id=user_id)
        await state.set_state(AdminUserActionStates.days)
        await message.answer("Enter number of days to add.")
        return
    async with async_session_maker() as session:
        if action == "suspend":
            ok = await update_user_status(session, user_id, UserStatus.SUSPENDED.value)
        elif action == "activate":
            ok = await update_user_status(session, user_id, UserStatus.ACTIVE.value)
        else:
            ok = await delete_user(session, user_id)
    await state.clear()
    await message.answer("Done." if ok else "User not found.", reply_markup=admin_keyboard())


@router.message(AdminUserActionStates.days)
async def admin_extend_days(message: Message, state: FSMContext) -> None:
    try:
        days = parse_positive_int(message.text, "Days")
    except ValueError as exc:
        await message.answer(str(exc))
        return
    data = await state.get_data()
    async with async_session_maker() as session:
        ok = await extend_access(session, data["user_id"], days)
    await state.clear()
    await message.answer("Done." if ok else "User not found.", reply_markup=admin_keyboard())


@router.message(F.text == "View Stats")
async def admin_stats(message: Message) -> None:
    if not await require_admin(message):
        return
    async with async_session_maker() as session:
        stats = await get_admin_stats(session)
    await message.answer("\n".join(f"{key}: {value}" for key, value in stats.items()))
