"""
Модуль с клавиатурами для бота
Содержит кнопки для удобного взаимодействия с пользователем
"""

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Клавиатура с основными командами
# Пользователь может нажать кнопку вместо ввода команды
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="/start")],      # Кнопка для старта
        [KeyboardButton(text="/add")],        # Кнопка для добавления задачи
        [KeyboardButton(text="/list")],       # Кнопка для просмотра списка
        [KeyboardButton(text="/list_csv")]    # Кнопка для скачивания CSV
    ],
    resize_keyboard=True,  # Кнопки будут меньшего размера
    one_time_keyboard=False  # Клавиатура не скрывается после нажатия
)
