from aiogram.filters.callback_data import CallbackData
from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from app.handlers.functions.video import get_available_qualities


async def quality_keyboard(bot, chat_id, url, media_type):
    result = get_available_qualities(url)

class QualityKeyboard:
    def __init__(self, result: list[int]):
        self.result = result
        self.builder = InlineKeyboardBuilder()

class QualityCallback(CallbackData, prefix="quality"):
    quality: str
    url_id: str

def get_quality_keyboard(result: list[int], url_id) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()


    for quality in result:
        builder.button(
            text=f"🎬 {quality}p",
            callback_data=QualityCallback(quality=str(quality),url_id=url_id).pack()
            )

    builder.adjust(2)
    return builder.as_markup()