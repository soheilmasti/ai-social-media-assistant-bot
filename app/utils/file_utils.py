from pathlib import Path
from uuid import uuid4

from app.core.config import get_settings


def ensure_storage_dir(*parts: str) -> Path:
    path = Path(get_settings().media_root).joinpath(*parts)
    path.mkdir(parents=True, exist_ok=True)
    return path


def unique_file_path(directory: Path, suffix: str) -> Path:
    return directory / f"{uuid4().hex}{suffix}"
