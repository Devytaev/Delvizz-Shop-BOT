import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config import BOT_TOKEN
from handlers import router
from database import create_table


logging.basicConfig(
    level=logging.INFO
)


bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(
        parse_mode=ParseMode.HTML
    )
)


dp = Dispatcher()

dp.include_router(router)


async def main():

    # Создаём таблицу базы данных
    create_table()

    print("📁 Папка запуска:")
    print(os.getcwd())

    print("✅ Delvizz Shop Bot запущен 24/7")

    try:
        await dp.start_polling(bot)

    except Exception as e:
        logging.error(
            f"Ошибка бота: {e}"
        )

    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
