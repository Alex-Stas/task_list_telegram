"""
Модуль для работы с базой данных SQLite
Содержит функции для создания таблицы и операций с задачами
"""

import sqlite3
from datetime import datetime
from bot.config import DATABASE_NAME


def init_db():
    """
    Создаёт таблицу tasks, если она ещё не существует.
    Таблица содержит:
    - id: уникальный идентификатор задачи
    - text: текст задачи
    - user: имя пользователя, создавшего задачу
    - created_at: дата и время создания задачи
    """
    # Подключаемся к базе данных (файл создастся автоматически)
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    # Создаём таблицу с полями
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            user TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    # Сохраняем изменения и закрываем соединение
    conn.commit()
    conn.close()


def add_task(text: str, user: str) -> int:
    """
    Добавляет новую задачу в базу данных.
    
    Аргументы:
        text: текст задачи
        user: имя пользователя
    
    Возвращает:
        id: id добавленной задачи
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    # Получаем текущее время
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Вставляем задачу в таблицу
    cursor.execute(
        "INSERT INTO tasks (text, user, created_at) VALUES (?, ?, ?)",
        (text, user, created_at)
    )

    # Получаем id последней добавленной задачи
    task_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return task_id


def get_all_tasks() -> list:
    """
    Получает все задачи из базы данных.
    
    Возвращает:
        list: список кортежей (id, text, user, created_at)
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    # Получаем все задачи, отсортированные по id
    cursor.execute("SELECT id, text, user, created_at FROM tasks ORDER BY id")
    tasks = cursor.fetchall()

    conn.close()

    return tasks


def get_tasks_csv() -> str:
    """
    Формирует CSV-строку со всеми задачами.
    
    Возвращает:
        str: текст в формате CSV
    """
    tasks = get_all_tasks()

    # Заголовки CSV
    csv_lines = ["id,text,user,created_at"]

    # Добавляем каждую задачу в CSV-формате
    for task in tasks:
        # Экранируем запятые в тексте задачи
        text = task[1].replace(',', ';')
        csv_lines.append(f"{task[0]},{text},{task[2]},{task[3]}")

    return "\n".join(csv_lines)
