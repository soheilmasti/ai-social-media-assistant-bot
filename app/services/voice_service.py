class VoiceTranscriptionNotConfigured(NotImplementedError):
    pass


async def transcribe_voice(file_path: str) -> str:
    raise VoiceTranscriptionNotConfigured(
        "Voice transcription is not configured for this MVP. Add OpenAI Whisper API or local Whisper here."
    )
