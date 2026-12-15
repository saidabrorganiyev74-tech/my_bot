import os
import logging
import asyncio

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message


load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()


@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("ASSALOMU ALEYKUM AKAJON!")


@dp.message(F.text)
async def get_text(messege:Message):
    if messege.text == "Salom":
        await  messege.reply("SALOM, QALANDAYSIZ")
    elif messege.text.lower()== "HI️":
        await messege.reply("HI🖐️")
    elif messege.text == "axmoq":
     await messege.reply(f"sen axmoqsan{messege.from_user.first_name}👊🫷")

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
