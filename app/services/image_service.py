from pathlib import Path

from PIL import Image
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.constants import IMAGE_SIZES, PLATFORM_IMAGE_FORMATS
from app.db.models import ImageAsset
from app.utils.file_utils import ensure_storage_dir, unique_file_path


def smart_center_crop(image: Image.Image, target_width: int, target_height: int) -> Image.Image:
    source_width, source_height = image.size
    source_ratio = source_width / source_height
    target_ratio = target_width / target_height
    if source_ratio > target_ratio:
        new_width = int(source_height * target_ratio)
        left = (source_width - new_width) // 2
        crop_box = (left, 0, left + new_width, source_height)
    else:
        new_height = int(source_width / target_ratio)
        top = (source_height - new_height) // 2
        crop_box = (0, top, source_width, top + new_height)
    return image.crop(crop_box).resize((target_width, target_height), Image.Resampling.LANCZOS)


async def process_image(
    session: AsyncSession,
    user_id: int,
    original_path: str,
    platform: str,
    content_generation_id: int | None = None,
) -> list[ImageAsset]:
    source = Path(original_path)
    output_dir = ensure_storage_dir("processed", str(user_id))
    formats = PLATFORM_IMAGE_FORMATS.get(platform, [platform])
    assets: list[ImageAsset] = []
    with Image.open(source) as img:
        img = img.convert("RGB")
        for format_name in formats:
            width, height = IMAGE_SIZES[format_name]
            processed = smart_center_crop(img, width, height)
            target = unique_file_path(output_dir, ".jpg")
            processed.save(target, format="JPEG", quality=88, optimize=True)
            asset = ImageAsset(
                user_id=user_id,
                content_generation_id=content_generation_id,
                original_file_path=str(source),
                processed_file_path=str(target),
                platform=platform,
                format_name=format_name,
                width=width,
                height=height,
            )
            session.add(asset)
            assets.append(asset)
    await session.commit()
    return assets
