import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 NAZARETYAN PROMO BOT\n\n"
        "Добро пожаловать!\n\n"
        "Команды:\n"
        "/start - Запуск бота\n"
        "/help - Помощь\n"
        "/promo - Реклама YouTube\n"
        "/status - Статус системы"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "NAZARETYAN PROMO\n"
        "Система продвижения YouTube и социальных сетей."
    )

async def promo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎵 NAZARETYAN-SERG\n"
        "Смотри мои музыкальные видео!\n"
        "https://www.youtube.com/@NAZARETYAN-SERG"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ Telegram Bot работает!\n"
        "📢 NAZARETYAN PROMO\n"
        "🌐 Другие площадки подключаются."
    )

def main():
    if not TOKEN:
        raise ValueError("Не найден TELEGRAM_BOT_TOKEN в .env")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("promo", promo))
    app.add_handler(CommandHandler("status", status))

    print("NAZARETYAN PROMO BOT запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()

