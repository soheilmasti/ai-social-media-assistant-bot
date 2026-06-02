from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.bot.handlers.user_flow import _generate_from_text
from app.bot.states.content_states import ContentStates
from app.core.constants import InputType
from app.services.voice_service import VoiceTranscriptionNotConfigured, transcribe_voice
from app.utils.file_utils import ensure_storage_dir, unique_file_path

router = Router()


@router.message(ContentStates.waiting_input, F.voice)
async def receive_voice(message: Message, state: FSMContext, db_user) -> None:
    directory = ensure_storage_dir("voice", str(message.from_user.id))
    target = unique_file_path(directory, ".ogg")
    file = await message.bot.get_file(message.voice.file_id)
    await message.bot.download_file(file.file_path, destination=target)
    try:
        text = await transcribe_voice(str(target))
    except VoiceTranscriptionNotConfigured as exc:
        await message.answer(str(exc))
        return
    await _generate_from_text(message, state, db_user, text, InputType.VOICE.value)
