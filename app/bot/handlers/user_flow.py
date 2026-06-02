from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.bot.keyboards.inline import (
    another_platform_keyboard,
    goal_keyboard,
    image_prompt_keyboard,
    language_keyboard,
    persona_keyboard,
    platform_keyboard,
    revision_keyboard,
)
from app.bot.states.content_states import ContentStates
from app.core.constants import InputType
from app.db.models import User
from app.db.session import async_session_maker
from app.services.content_service import format_generated_content, get_history, save_generation
from app.services.gemini_service import GeminiService

router = Router()


@router.message(F.text == "Generate Content")
async def generate_content(message: Message, state: FSMContext, db_user: User | None = None) -> None:
    if not db_user:
        await message.answer("Please send /start to log in.")
        return
    await state.set_state(ContentStates.platform)
    await message.answer("Select platform.", reply_markup=platform_keyboard())


@router.callback_query(ContentStates.platform, F.data.startswith(("platform:", "again:")))
async def select_platform(callback: CallbackQuery, state: FSMContext) -> None:
    platform = callback.data.split(":", 1)[1]
    await state.update_data(platform=platform)
    await state.set_state(ContentStates.language)
    await callback.message.edit_text("Select output language.", reply_markup=language_keyboard())


@router.callback_query(ContentStates.language, F.data.startswith("language:"))
async def select_language(callback: CallbackQuery, state: FSMContext) -> None:
    await state.update_data(language=callback.data.split(":", 1)[1])
    await state.set_state(ContentStates.goal)
    await callback.message.edit_text("Select content goal.", reply_markup=goal_keyboard())


@router.callback_query(ContentStates.goal, F.data.startswith("goal:"))
async def select_goal(callback: CallbackQuery, state: FSMContext) -> None:
    await state.update_data(goal=callback.data.split(":", 1)[1])
    await state.set_state(ContentStates.persona)
    await callback.message.edit_text("Select writing persona.", reply_markup=persona_keyboard())


@router.callback_query(ContentStates.persona, F.data.startswith("persona:"))
async def select_persona(callback: CallbackQuery, state: FSMContext) -> None:
    await state.update_data(persona=callback.data.split(":", 1)[1])
    await state.set_state(ContentStates.waiting_input)
    await callback.message.edit_text("Send your text or voice message.")


@router.message(ContentStates.waiting_input, F.text)
async def receive_text(message: Message, state: FSMContext, db_user: User) -> None:
    await _generate_from_text(message, state, db_user, message.text, InputType.TEXT.value)


async def _generate_from_text(message: Message, state: FSMContext, db_user: User, text: str, input_type: str) -> None:
    data = await state.get_data()
    await message.answer("Generating content...")
    try:
        content = await GeminiService().generate(
            db_user,
            text,
            data["platform"],
            data["language"],
            data["goal"],
            data["persona"],
        )
    except Exception as exc:
        await message.answer(f"Gemini request failed gracefully: {exc}")
        return
    async with async_session_maker() as session:
        generation = await save_generation(
            session,
            db_user,
            data["platform"],
            data["language"],
            data["goal"],
            data["persona"],
            input_type,
            text,
            content,
        )
    formatted = format_generated_content(content)
    await state.update_data(previous_output=formatted, generation_id=generation.id, original_text=text)
    await state.set_state(ContentStates.revision)
    await message.answer(formatted, reply_markup=revision_keyboard())


@router.callback_query(ContentStates.revision, F.data.startswith("revise:"))
async def revise_content(callback: CallbackQuery, state: FSMContext) -> None:
    data = await state.get_data()
    requested_change = callback.data.split(":", 1)[1]
    await callback.message.answer("Revising...")
    try:
        content = await GeminiService().revise(data["previous_output"], requested_change, data["language"])
    except Exception as exc:
        await callback.message.answer(f"Gemini revision failed gracefully: {exc}")
        return
    formatted = format_generated_content(content)
    await state.update_data(previous_output=formatted)
    await callback.message.answer(formatted, reply_markup=revision_keyboard())


@router.callback_query(ContentStates.revision, F.data == "image_prompt")
async def ask_image(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(ContentStates.image_prompt)
    await callback.message.answer("Do you want to upload an image?", reply_markup=image_prompt_keyboard())


@router.callback_query(ContentStates.image_prompt, F.data == "skip_image")
async def skip_image(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(ContentStates.platform)
    await callback.message.answer("Generate this content for another platform?", reply_markup=another_platform_keyboard())


@router.callback_query(ContentStates.image_prompt, F.data == "upload_image")
async def upload_image(callback: CallbackQuery, state: FSMContext) -> None:
    await state.set_state(ContentStates.waiting_image)
    await callback.message.answer("Upload an image.")


@router.callback_query(F.data == "finish")
async def finish(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await callback.message.answer("Finished.")


@router.message(F.text == "History")
async def history(message: Message, db_user: User | None = None) -> None:
    if not db_user:
        await message.answer("Please send /start to log in.")
        return
    async with async_session_maker() as session:
        items = await get_history(session, db_user.id)
    if not items:
        await message.answer("No generations yet.")
        return
    lines = []
    for item in items[:10]:
        lines.append(f"#{item.id} {item.platform} / {item.language}\n{(item.generated_title or '')[:120]}")
    await message.answer("\n\n".join(lines))
