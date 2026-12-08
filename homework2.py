import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message


BOT_TOKEN = "9186729920:AAHNMd1hcg8McG6xztjF6T3DmkCcSivTdOQ"


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("about"))
async def about(message: Message):
    await message.answer("Я Cyberx5!(бот). Умею здороваться по имени и прощаться.")


@dp.message(F.text.lower() == "пока")
async def bye(message: Message):
    await message.answer("Пока! Буду ждать следующего визита")


async def main():
    await dp.start_polling(bot)

asyncio.run(main())