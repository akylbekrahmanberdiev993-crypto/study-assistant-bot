# ==========================================
# TELEGRAM STUDY ASSISTANT BOT
# ВЕСЬ КОД В ОДНОМ ФАЙЛЕ
# ==========================================

import sqlite3

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# ==========================================
# TOKEN БОТА
# ==========================================

TOKEN = "8882764921:AAEoFgdynfO2IrsJY5STloV3VAlOeDxhrJE"

# ==========================================
# БАЗА ДАННЫХ SQLITE
# ==========================================

conn = sqlite3.connect("chatbot.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    username TEXT,
    message TEXT
)
''')

conn.commit()

# ==========================================
# СОХРАНЕНИЕ СООБЩЕНИЙ
# ==========================================

def save_message(user_id, username, message):
    cursor.execute(
        "INSERT INTO history (user_id, username, message) VALUES (?, ?, ?)",
        (user_id, username, message)
    )
    conn.commit()

# ==========================================
# ПОЛУЧЕНИЕ ИСТОРИИ
# ==========================================

def get_history(user_id):
    cursor.execute(
        "SELECT message FROM history WHERE user_id=?",
        (user_id,)
    )

    return cursor.fetchall()

# ==========================================
# ОТВЕТЫ БОТА
# ==========================================

responses = {
    "привет": "Привет! Я Study Assistant Bot.",
    "как дела": "У меня всё отлично!",
    "python": "Python — популярный язык программирования.",
    "экзамен": "Не забудь подготовиться заранее.",
    "бот": "Я учебный Telegram-бот.",
    "sqlite": "SQLite используется для хранения данных.",
    "telegram": "Telegram Bot API позволяет создавать ботов.",
    "помощь": "Доступные команды: /start /help /history",
    "университет": "Главное — регулярно учиться.",
    "сессия": "Удачи на сессии!",
    "математика": "Математика полезна для программирования.",
    "физика": "Физика развивает аналитическое мышление.",
    "github": "GitHub используется для хранения проектов.",
    "проект": "Финальный проект нужно защитить.",
    "пока": "До встречи!"
}

# ==========================================
# КОМАНДА /start
# ==========================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "Привет! Я Study Assistant Bot.\n"
        "Напиши сообщение."
    )

# ==========================================
# КОМАНДА /help
# ==========================================

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = (
        "Доступные команды:\n\n"
        "/start — запуск бота\n"
        "/help — помощь\n"
        "/history — история сообщений"
    )

    await update.message.reply_text(text)

# ==========================================
# КОМАНДА /history
# ==========================================

async def history(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_id = update.effective_user.id

    messages = get_history(user_id)

    if not messages:
        await update.message.reply_text(
            "История сообщений пуста."
        )
        return

    history_text = "\n".join(
        [msg[0] for msg in messages[-10:]]
    )

    await update.message.reply_text(
        f"Последние сообщения:\n\n{history_text}"
    )

# ==========================================
# ОБРАБОТКА СООБЩЕНИЙ
# ==========================================

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    message = update.message.text.lower().strip()

    user = update.effective_user

    # Проверка пустого сообщения
    if not message:

        await update.message.reply_text(
            "Вы отправили пустое сообщение."
        )

        return

    # Сохраняем сообщение
    save_message(
        user.id,
        user.username,
        message
    )

    # Ищем ответ
    response = responses.get(
        message,
        "Извините, я пока не знаю ответ на этот вопрос."
    )

    # Отправляем ответ
    await update.message.reply_text(response)

# ==========================================
# ОБРАБОТКА ОШИБОК
# ==========================================

async def error_handler(update: object,
                        context: ContextTypes.DEFAULT_TYPE):

    print(f"Ошибка: {context.error}")

# ==========================================
# ГЛАВНАЯ ФУНКЦИЯ
# ==========================================

def main():

    app = ApplicationBuilder().token(TOKEN).build()

    # Команды
    app.add_handler(
        CommandHandler("start", start)
    )

    app.add_handler(
        CommandHandler("help", help_command)
    )

    app.add_handler(
        CommandHandler("history", history)
    )

    # Сообщения
    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            handle_message
        )
    )

    # Ошибки
    app.add_error_handler(error_handler)

    print("Бот запущен...")

    # Запуск
    app.run_polling()

# ==========================================
# ЗАПУСК ПРОГРАММЫ
# ==========================================

if __name__ == "__main__":
    main()

