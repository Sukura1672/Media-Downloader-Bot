from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup



async def format(url_id):
    what = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📹 Видео", callback_data=f"video|{url_id}")],
        [InlineKeyboardButton(text="🔊 Аудио", callback_data=f"audio|{url_id}")]
])
    return what