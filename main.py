import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from config import BOT_TOKEN, OWNER_ID
from database import initialize_database
from anti_spam import is_flood
from moderation import add_warning, get_warnings
from reports import create_report
from admin_panel import get_admin_panel

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك في Guardian 🛡️\n"
        "بوت حماية وإدارة المجموعة.\n"
        "استخدم /help لمعرفة الأوامر."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - بدء البوت\n"
        "/help - المساعدة\n"
        "/panel - لوحة المالك\n"
        "/status - حالة البوت\n"
        "/report - إرسال بلاغ"
    )


async def panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("غير مصرح لك باستخدام لوحة المالك.")
        return

    await update.message.reply_text(
        "لوحة تحكم Guardian:",
        reply_markup=get_admin_panel()
    )


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Guardian يعمل حالياً 🛡️")


async def report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reason = " ".join(context.args)

    if not reason:
        await update.message.reply_text(
            "استخدم الأمر هكذا:\n/report سبب البلاغ"
        )
        return

    report_id = create_report(
        update.effective_user.id,
        update.effective_chat.id,
        reason
    )

    await update.message.reply_text(
        f"تم تسجيل البلاغ بنجاح. رقم البلاغ: {report_id}"
    )


async def moderate_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.effective_message
    user = update.effective_user
    chat = update.effective_chat

    if not message or not user or user.is_bot:
        return

    if user.id == OWNER_ID:
        return

    if message.sender_chat:
        return

    if is_flood(chat.id, user.id):
        try:
            await message.delete()
            add_warning(user.id, chat.id, "إرسال متكرر بسرعة")
            count = get_warnings(user.id, chat.id)

            await context.bot.send_message(
                chat_id=chat.id,
                text=f"تم تسجيل مخالفة بسبب الإرسال المتكرر. التحذيرات: {count}",
            )
        except Exception:
            logger.exception("Moderation action failed")


async def handle_buttons(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    if query.from_user.id != OWNER_ID:
        await query.edit_message_text("غير مصرح لك.")
        return

    if query.data == "status":
        await query.edit_message_text("Guardian يعمل حالياً.")

    elif query.data == "security":
        await query.edit_message_text(
            "الحماية الأساسية مفعلة.\n"
            "إعدادات الحماية المتقدمة لم تُربط بعد."
        )

    elif query.data == "reports":
        await query.edit_message_text(
            "راجع البلاغات من قاعدة البيانات."
        )

    elif query.data == "stats":
        await query.edit_message_text("الإحصائيات قيد التطوير.")

    elif query.data == "emergency":
        await query.edit_message_text(
            "وضع الطوارئ لم يتم تفعيله بعد."
        )


def main():
    initialize_database()

    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("panel", panel))
    application.add_handler(CommandHandler("status", status))
    application.add_handler(CommandHandler("report", report))

    application.add_handler(
        MessageHandler(
            filters.ChatType.GROUPS & filters.ALL & ~filters.COMMAND,
            moderate_message
        )
    )

    application.add_handler(
        __import__(
            "telegram.ext",
            fromlist=["CallbackQueryHandler"]
        ).CallbackQueryHandler(handle_buttons)
    )

    logger.info("Guardian is starting...")
    application.run_polling()


if __name__ == "__main__":
    main()
