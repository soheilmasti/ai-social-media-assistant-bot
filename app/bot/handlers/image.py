from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import FSInputFile, Message

from app.bot.keyboards.inline import another_platform_keyboard
from app.bot.states.content_states import ContentStates
from app.db.session import async_session_maker
from app.services.image_service import process_image
from app.utils.file_utils import ensure_storage_dir, unique_file_path

router = Router()


@router.message(ContentStates.waiting_image, F.photo | F.document)
async def receive_image(message: Message, state: FSMContext, db_user) -> None:
    data = await state.get_data()
    directory = ensure_storage_dir("original", str(message.from_user.id))
    file_id = message.photo[-1].file_id if message.photo else message.document.file_id
    suffix = ".jpg"
    if message.document and message.document.file_name:
        suffix = "." + message.document.file_name.rsplit(".", 1)[-1]
    target = unique_file_path(directory, suffix)
    file = await message.bot.get_file(file_id)
    await message.bot.download_file(file.file_path, destination=target)
    async with async_session_maker() as session:
        assets = await process_image(
            session,
            db_user.id,
            str(target),
            data["platform"],
            data.get("generation_id"),
        )
    for asset in assets:
        await message.answer_document(FSInputFile(asset.processed_file_path), caption=f"{asset.format_name} {asset.width}x{asset.height}")
    await state.set_state(ContentStates.platform)
    await message.answer("Generate this content for another platform?", reply_markup=another_platform_keyboard())
