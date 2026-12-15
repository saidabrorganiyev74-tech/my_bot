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
IMAGE = "https://img.magnific.com/premium-photo/young-beautiful-blonde-woman-wearing-casual-sweater-red-isolated-background-approving-doing-positive-gesture-with-hand-thumbs-up-smiling-happy-success-winner-gesture_839833-36508.jpg"

@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer("ASSALOMU ALEYKUM AKAJON!")


@dp.message(F.text)
async def get_text(messege:Message):...


@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption="Zo'rrr")
    # if messege.text == "Salom":
    #     await  messege.reply("SALOM, QALANDAYSIZ")
    # elif messege.text.lower()== "hi":
    #     await messege.reply("HI🖐️")
    # elif messege.text == "axmoq":
    #  await messege.reply(f"sen axmoqsan{messege.from_user.first_name}👊🫷")

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
