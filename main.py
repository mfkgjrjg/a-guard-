
import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = os.getenv("OWNER_ID")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك في Guardian 🛡️\n"
        "بوت إدارة وحماية المجموعة.\n"
        "استخدم /help لمعرفة الأوامر."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أوامر Guardian:\n"
        "/start - بدء البوت\n"
        "/help - المساعدة\n"
        "/status - حالة البوت"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Guardian يعمل حالياً.")

def main():
    if not BOT_TOKEN or not OWNER_ID:
        raise RuntimeError("Missing BOT_TOKEN or OWNER_ID environment variable.")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("status", status))

    logging.info("Guardian is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
