# Конфигурация бота
# Настройки загружаются из файла .env

from dotenv import load_dotenv
import os

# Загружаем переменные из .env файла
load_dotenv()

# Токен бота из переменной окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Название файла базы данных
DATABASE_NAME = "tasks.db"
