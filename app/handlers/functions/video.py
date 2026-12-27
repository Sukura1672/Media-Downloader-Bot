import asyncio
import hashlib
import os
import yt_dlp
import uuid
import time
import math
from aiogram.types import FSInputFile
from pathlib import Path
from aiogram.types import CallbackQuery
from aiogram.enums import ChatAction
from contextlib import suppress


def generate_url_id(url: str):
    return hashlib.md5(url.encode()).hexdigest()

async def update_chat_action(bot, chat_id):
     while True:
        await bot.send_chat_action(chat_id=chat_id, action=ChatAction.UPLOAD_VIDEO)
        await asyncio.sleep(4)
    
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
                    result = sorted_quality[:1]
                else:
                    result = sorted_quality
                if not sorted_quality:
                    return
                return(result)
    

    
async def download_videomedia_and_send(bot, chat_id, url: str, media_type, quality: int):
    unique_name = f"video_{uuid.uuid4().hex}"
    ytdl_opts = {
        **YT_OPTS_BASE, 
        "format": f"bestvideo[height={quality}]+bestaudio/best",
        "paths": {"home": "downloads"},
        "socket_timeout": 30,
        "retries": 3,
        "fragment_retries": 2,
        "concurrent_fragment_downloads": 4

    }

    filename = None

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
        file_size = os.path.getsize(filename)
        max_size = 1900*1024**2
        parts_count = math.ceil(file_size/max_size)
        if parts_count > 5:
            await bot.send_message(chat_id, "❌ Файл слишком велик!")
        elif 2 <= parts_count <= 5:
            process = await asyncio.create_subprocess_exec(
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            filename,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        
            stdout, stderr = await process.communicate()
            if process.returncode != 0:
                raise RuntimeError(stderr.decode())
            duration = float(stdout.decode().strip())

            segment_time = duration / parts_count

            output_pattern = f"downloads/{unique_name}_part_%03d.mp4"

            process = await asyncio.create_subprocess_exec(
            "ffmpeg",
            "-i", filename,
            "-map", "0",
            "-c", "copy",
            "-f", "segment",
            "-segment_time", str(segment_time),
            "-reset_timestamps", "1",
            output_pattern,
            stdout=asyncio.subprocess.DEVNULL,
            stderr=asyncio.subprocess.PIPE
        )

            _, stderr = await process.communicate()

            if process.returncode != 0:
                raise RuntimeError(stderr.decode())

            parts =sorted(Path("downloads").glob(f"{unique_name}_part_*.mp4"))

        
        end_time = time.time()
        elapsed_time = end_time - start_time
        minutes, seconds = divmod(int(elapsed_time), 60)

        if media_type == "video":
            task = asyncio.create_task(update_chat_action(bot, chat_id))
            try:
                if parts_count == 1:
                    media_file = FSInputFile(filename)
                    await bot.send_video(chat_id, media_file, caption=f"✅ Готово!\n\n⏰ Время загрузки: {minutes} мин. и  {seconds} сек.")
                elif 2 <= parts_count <= 5:
                    for i, part in enumerate(parts, start=1):
                        await bot.send_video(chat_id, FSInputFile(part), caption=f"🎬 Часть {i}/{len(parts)}\n\n⏰ Время загрузки: {minutes} мин. и  {seconds} сек.")
            finally:
                task.cancel()
                with suppress(asyncio.CancelledError):
                    await task

    except Exception as e:
            await bot.send_message(chat_id, f"Ошибка: {e}")

    finally:
        if filename and os.path.exists(filename):
            os.remove(filename)
        for part in Path("downloads").glob(f"{unique_name}_part_*.mp4"):
            part.unlink(missing_ok=True)