import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
import yt_dlp

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def music_handler(message: Message):
    query = message.text

    await message.answer("⏳ Qidirilmoqda...")

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'music.%(ext)s',
        'quiet': True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch:{query}", download=True)
            filename = ydl.prepare_filename(info['entries'][0])

        await message.answer_audio(types.FSInputFile(filename))

    except:
        await message.answer("❌ Topilmadi")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
