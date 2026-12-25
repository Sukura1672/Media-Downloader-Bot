import asyncio
import app.keyboards.inline_keyboard as ik
import app.handlers.functions.video as f

from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from aiogram import types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import app.handlers.state as s
import app.handlers.functions.video as hfv
import app.url_storage as storage

router = Router()


@router.message(CommandStart())
async def start_cmd(message: Message):
    await message.answer("Приветствую! 👋\n\nℹ️ Чтобы скачать Youtube/TikTok видео просто отправьте ссылку")
@router.message(lambda message: "tiktok.com" in message.text or "youtube.com" in message.text or "youtu.be" in message.text)
async def check(message: Message):
    url = message.text.strip()
    url_id = hfv.generate_url_id(url)
    storage.url_storage[url_id] = url
    storage.save_url_storage(storage.url_storage)
    storage.url_storage = storage.load_url_storage()
    await message.answer("❓ Что будем загружать?", reply_markup=await ik.format(url_id))
