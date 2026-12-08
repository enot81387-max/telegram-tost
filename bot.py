import os
import asyncio
from aiogram import Bot, Dispatcher

async def main():
    # Читаем токен из переменной окружения!
    token = os.environ.get("BOT_TOKEN") 
    bot = Bot(token=token)
    dp = Dispatcher()
    # ... ваши хендлеры ...
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())