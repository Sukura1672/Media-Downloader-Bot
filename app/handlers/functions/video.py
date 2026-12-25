import asyncio
import hashlib
import os
import yt_dlp
import uuid
import time
from aiogram.types import FSInputFile
from pathlib import Path
from aiogram.types import CallbackQuery


def generate_url_id(url: str):
    return hashlib.md5(url.encode()).hexdigest()



YT_OPTS_BASE = {
    "quiet": True,
    "no_warnings": True,
    "noplaylist": True,
    "merge_output_format": "mp4",
    "restrictfilenames": True,
    "youtube": "player-client=web_embedded,web,tv"
}

def get_available_qualities(url: str) -> list[int]:
    with yt_dlp.YoutubeDL({}) as ydk:
                information = ydk.extract_info(url, download=False)
                heights = set()
    
                for fmt in information['formats']:
                    h = fmt.get("height")
                    if h is not None:
                        heights.add(h)
                sorted_quality = sorted(heights, reverse=True)
                if sorted_quality[0] == 2160:
                    result = sorted_quality[:6]
                elif sorted_quality[0] == 1440:
                    result = sorted_quality[:5]
                elif sorted_quality[0] == 1080:
                    result = sorted_quality[:4]
                elif sorted_quality[0] == 720:
                    result = sorted_quality[:1] + sorted_quality[2:4]
                elif sorted_quality[0] == 480:
                    result = sorted_quality[:2]
                elif sorted_quality[0] == 360:
                    result = sorted_quality[0]
                else:
                    result = sorted_quality
                if not sorted_quality:
                    return
                return(result)
    
unique_name = f"video_{uuid.uuid4().hex}"
    
async def download_videomedia_and_send(bot, chat_id, url: str, media_type, quality: int):
    ytdl_opts = {
        **YT_OPTS_BASE, 
        "format": f"bestvideo[height={quality}]+bestaudio/best",
        "outtmpl": f"downloads/%{unique_name}s.{'mp4'}",
        "socket_timeout": 30,
        "retries": 3,
        "fragment_retries": 4,
        "concurrent_fragment_downloads": 4
    }

    
    
    try:
        start_time = time.time()
                
        def download_video_sync(url):
            with yt_dlp.YoutubeDL(ytdl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                if 'requested_downloads' in info and info['requested_downloads'] and media_type == "video":
                    filename = info['requested_downloads'][0]['filepath']
                else:
                    filename = ydl.prepare_filename(info)
            return(filename)
        
        filename = await asyncio.to_thread(download_video_sync, url)
        
        end_time = time.time()
        elapsed_time = end_time - start_time
        file_size = os.path.getsize(filename)
        if file_size > 1_610_612_736:
            await bot.send_message("❌ Ошибка: Файл слишком велик!")

        try:
            media_file = FSInputFile(filename)
            if media_type == "video":
                await bot.send_video(chat_id, media_file, caption=f"✅ Готово!\n\n⏰ Время загрузки: {elapsed_time:.2f} секунд")
        finally:
            if os.path.exists(filename):
                os.remove(filename)

    except Exception as e:
            await bot.send_message(chat_id, f"Ошибка: {e}")