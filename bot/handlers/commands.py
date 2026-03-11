"""
Обработчики команд бота
Здесь описано, как бот реагирует на команды пользователя
"""

import csv
import io
from aiogram import types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

# Импортируем модули проекта
from bot.database import db
from bot.keyboards.kb import main_keyboard


# Состояния для машины состояний (FSM)
# Нужно для обработки ввода текста задачи после команды /add
class AddTaskStates(StatesGroup):
    """Группа состояний для добавления задачи"""
    waiting_for_task_text = State()  # Ожидание ввода текста задачи


# Хэндлер (обработчик) команды /start
async def cmd_start(message: types.Message):
    """
    Обрабатывает команду /start.
    Приветствует пользователя и показывает доступные команды.
    """
    await message.answer(
        text="👋 Привет! Я бот для управления задачами.\n\n"
             "Вот что я умею:\n"
             "• /add - добавить новую задачу\n"
             "• /list - посмотреть все задачи\n"
             "• /list_csv - скачать задачи в CSV-файле\n\n"
             "Выбери команду или нажми на кнопку:",
        reply_markup=main_keyboard  # Показываем клавиатуру
    )


# Хэндлер команды /add
async def cmd_add(message: types.Message, state: FSMContext):
    """
    Обрабатывает команду /add.
    Просит пользователя ввести текст задачи.
    """
    await message.answer(
        text="📝 Введи текст задачи:"
    )
    # Устанавливаем состояние "ожидание текста задачи"
    await state.set_state(AddTaskStates.waiting_for_task_text)


# Хэндлер для получения текста задачи
async def process_task_text(message: types.Message, state: FSMContext):
    """
    Обрабатывает введённый пользователем текст задачи.
    Сохраняет задачу в базу данных.
    """
    # Получаем текст задачи от пользователя
    task_text = message.text
    # Получаем имя пользователя (или username, или имя)
    user_name = message.from_user.full_name or message.from_user.username or "Unknown"

    # Сохраняем задачу в базу данных
    task_id = db.add_task(text=task_text, user=user_name)

    # Отправляем подтверждение пользователю
    await message.answer(
        text=f"✅ Задача добавлена!\n"
             f"ID: {task_id}\n"
             f"Текст: {task_text}",
        reply_markup=main_keyboard
    )

    # Сбрасываем состояние
    await state.clear()


# Хэндлер команды /list
async def cmd_list(message: types.Message):
    """
    Обрабатывает команду /list.
    Показывает все задачи в виде текста.
    """
    # Получаем все задачи из базы данных
    tasks = db.get_all_tasks()

    if not tasks:
        # Если задач нет
        await message.answer(
            text="📋 Задач пока нет. Добавь первую командой /add",
            reply_markup=main_keyboard
        )
        return

    # Формируем текст со списком задач
    tasks_text = "📋 Список всех задач:\n\n"

    for task in tasks:
        task_id, text, user, created_at = task
        tasks_text += f"#{task_id} | {text}\n"
        tasks_text += f"   👤 {user} | 📅 {created_at}\n\n"

    await message.answer(text=tasks_text, reply_markup=main_keyboard)


# Хэндлер команды /list_csv
async def cmd_list_csv(message: types.Message):
    """
    Обрабатывает команду /list_csv.
    Отправляет файл с задачами в формате CSV.
    """
    # Получаем CSV-строку
    csv_content = db.get_tasks_csv()

    # Создаём файловый объект из строки
    csv_file = io.StringIO(csv_content)

    # Проверяем, есть ли задачи
    tasks = db.get_all_tasks()
    if not tasks:
        await message.answer(
            text="📋 Задач пока нет. Добавь первую командой /add",
            reply_markup=main_keyboard
        )
        return

    # Отправляем файл пользователю
    # Добавляем BOM для правильной кодировки в Excel
    await message.answer_document(
        document=types.BufferedInputFile(
            "\ufeff".encode('utf-8') + csv_content.encode('utf-8'),
            filename="tasks.csv"
        ),
        caption="📥 Вот твой файл со списком задач:",
        reply_markup=main_keyboard
    )
