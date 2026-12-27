import hashlib
import os
import yt_dlp
import time
import uuid
import asyncio
from aiogram.types import FSInputFile
from pathlib import Path
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.types import Message
from aiogram.enums import ChatAction
from contextlib import suppress

def generate_url_id(url: str):
    return hashlib.md5(url.encode()).hexdigest()

async def update_chat_audio_action(bot, chat_id):
    while True:
        await bot.send_chat_action(chat_id=chat_id, action=ChatAction.UPLOAD_VOICE)


async def download_audio_and_send(bot, chat_id, url, media_type):
    unique_name = f"audio_{uuid.uuid4().hex}"
    ytdl_audio_opts = {
        "format": "bestaudio[ext=m4a]/bestaudio",
        "postprocessors": [{
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "256"
                }],
        "outtmpl": f"downloads/%{unique_name}s.{'m4a'}",
        "youtube": "player-client=web_embedded,web,tv"
    }

    try:
        start_time = time.time()

        def download_audio_sync(url):
            with yt_dlp.YoutubeDL(ytdl_audio_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                
                if 'requested_downloads' in info and info['requested_downloads']:
                    filename = info['requested_downloads'][0]['filepath']
                else:
                    filename = ydl.prepare_filename(info)
            return(filename)

        filename = await asyncio.to_thread(download_audio_sync, url)
        end_time = time.time()
        elapsed_time = end_time - start_time
        file_size = os.path.getsize(filename)


        
        media_file = FSInputFile(filename)
        if media_type == "audio":
            try:
                task = asyncio.create_task(update_chat_audio_action(chat_id, bot))
                await bot.send_audio(chat_id, media_file, caption=f"✅ Готово!\n\n⏰ Время загрузки: {elapsed_time:.2f} секунд")
            finally:
                task.cancel()
                with suppress(asyncio.CancelledError):
                    await task
        

    except Exception as e:
        await bot.send_message(chat_id, f"Ошибка: {e}")

    finally:
        if os.path.exists(filename):
            os.remove(filename)