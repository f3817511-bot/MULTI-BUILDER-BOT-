import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, BotCommand

BOT_TOKEN = "8582933626:AAE5DnjN51JVs6pgxl2XVrtdWxQamsJsrnk" 

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("Salom! Men botman. Qanday yordam bera olaman?")

@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("Yordam: /start - Boshlash")

async def main():
    print("Bot ishga tushdi!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
