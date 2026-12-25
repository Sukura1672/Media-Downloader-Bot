import asyncio
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram import Router, F, Bot
from app.handlers.functions.video import download_videomedia_and_send, get_available_qualities
from app.handlers.functions.audio import download_audio_and_send
import app.handlers.state as s
import app.keyboards.inline_keyboard as ik
import app.url_storage as storage
from app.keyboards.inline_builder import get_quality_keyboard, QualityCallback
from urllib.parse import urlparse

cb = Router()


def is_auto_quality_url(url: str) -> bool:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    path = parsed.path.lower()

    is_tiktok = (
        host == "tiktok.com"
        or host.endswith(".tiktok.com")
    )

    is_shorts = (
        (host == "youtube.com" or host.endswith(".youtube.com"))
        and path.startswith("/shorts/")
    )

    return is_tiktok or is_shorts


@cb.callback_query(lambda callback: "video" in callback.data or "audio" in callback.data)
async def format_selection(callback: CallbackQuery, bot: Bot):
    storage.url_storage = storage.load_url_storage()  
    action, url_id = callback.data.split("|")
    url = storage.url_storage.get(url_id)

    if not url:
            await callback.answer("❌ Ошибка: URL не найден!")
            return
    
    await callback.answer("✅ Подтвержденно!")
    

    if action == "video":
        result = await asyncio.to_thread(get_available_qualities, url)
        if is_auto_quality_url(url):
            quality = max(result)
            await callback.message.answer("ℹ️ Начинаю загрузку видео...")
            await download_videomedia_and_send(bot, callback.message.chat.id, url, quality=int(quality), media_type='video')
        else:
            await callback.message.answer("Выберите качество, в котором будет загружаться видео:", reply_markup=get_quality_keyboard(result, url_id))

    elif action == "audio":
            await callback.message.answer("ℹ️ Начинаю загрузку аудио...")
            await download_audio_and_send(bot, callback.message.chat.id, url, media_type='audio')

@cb.callback_query(QualityCallback.filter())
async def quality_selection(callback: CallbackQuery, callback_data: QualityCallback, bot: Bot):
    quality = callback_data.quality
    url_id = callback_data.url_id
    await callback.answer("✅ Подтвержденно!")
    storage.url_storage = storage.load_url_storage()
    url = storage.url_storage.get(url_id)

    if not url:
        await callback.answer("❌ Ошибка: URL не найден!")
        return
    await callback.answer("✅ Подтвержденно!")
    await callback.message.answer("ℹ️ Начинаю загрузку видео...")
    await download_videomedia_and_send(bot, callback.message.chat.id, url, quality=int(quality), media_type='video')

    
    