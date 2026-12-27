import asyncio
import os
import logging
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.telegram import TelegramAPIServer
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from dotenv import load_dotenv
from app.handlers.commands import router
from app.handlers.callback import cb

async def start_up(dispatcher: Dispatcher):
    print("Starting up...")

async def shut_down(dispatcher: Dispatcher):
    print("Shutting down...")

async def main():
    load_dotenv()
    LOCAL_BOT_API_URL = os.getenv('LOCAL_BOT_API_URL')
    session = AiohttpSession(
    api=TelegramAPIServer.from_base(LOCAL_BOT_API_URL),
    timeout = 1800)
    bot = Bot(token=os.getenv('TOKEN'), session=session)
    logging.basicConfig(level=logging.INFO)
    dp = Dispatcher()
    try:
        if not os.path.exists("downloads"):
            os.makedirs("downloads")
        dp.startup.register(start_up)
        dp.shutdown.register(shut_down)
        dp.include_router(router)
        dp.include_router(cb)
        await dp.start_polling(bot)
        await bot.session.close()
    except Exception as ex:
        print(f"Ошибка тут: {ex}")



if __name__ == '__main__':
    asyncio.run(main())