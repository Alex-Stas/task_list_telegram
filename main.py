"""
Главный файл запуска Telegram-бота
Точка входа в приложение
"""

import asyncio
from aiogram import Dispatcher, Bot
from aiogram.fsm.storage.memory import MemoryStorage

# Импортируем конфигурацию и функции инициализации
from bot import config
from bot.database import db
from bot.handlers import commands

# Импортируем типы для регистрации хэндлеров
from aiogram import types
from aiogram.filters import Command


async def main():
    """
    Главная функция запуска бота.
    Выполняет инициализацию и запуск polling (получения обновлений).
    """
    # Инициализируем базу данных (создаём таблицу)
    db.init_db()
    print("✅ База данных инициализирована")

    # Создаём объект бота
    bot = Bot(token=config.BOT_TOKEN)

    # Создаём хранилище для состояний (FSM)
    # MemoryStorage хранит состояния в оперативной памяти
    storage = MemoryStorage()

    # Создаём диспетчер (обрабатывает входящие обновления)
    dp = Dispatcher(bot=bot, storage=storage)

    # Регистрируем обработчики команд
    # Регистрация команды /start
    dp.message.register(commands.cmd_start, Command(commands="start"))

    # Регистрация команды /add
    dp.message.register(commands.cmd_add, Command(commands="add"))

    # Регистрация обработчика текста задачи
    # Сработает, когда бот в состоянии ожидания текста задачи
    dp.message.register(
        commands.process_task_text,
        commands.AddTaskStates.waiting_for_task_text
    )

    # Регистрация команды /list
    dp.message.register(commands.cmd_list, Command(commands="list"))

    # Регистрация команды /list_csv
    dp.message.register(commands.cmd_list_csv, Command(commands="list_csv"))

    print("🤖 Бот запущен! Нажми Ctrl+C для остановки")

    # Запускаем бота в режиме polling
    # Бот будет постоянно получать обновления от Telegram
    await dp.start_polling(bot)


# Точка входа: если запускаем этот файл напрямую
if __name__ == "__main__":
    try:
        # Запускаем асинхронную функцию main
        asyncio.run(main())
    except KeyboardInterrupt:
        # Обработка остановки бота (Ctrl+C)
        print("\n🛑 Бот остановлен")
    finally:
        # Закрываем сессию бота
        pass
