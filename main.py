import os
import threading
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.environ["BOT_TOKEN"]
OWNER_ID = int(os.environ["OWNER_ID"])

app = Flask(__name__)

@app.get("/")
def home():
    return "Bot is running!"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً!\n\n"
        "أرسل رسالتك هنا، وستصل بشكل مجهول."
    )

async def receive_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    text = update.message.text

    if text:
        await context.bot.send_message(
            chat_id=OWNER_ID,
            text=f"📩 رسالة مجهولة:\n\n{text}"
        )

        await update.message.reply_text(
            "✅ تم إرسال رسالتك بشكل مجهول."
        )

async def run_bot():
    application = Application.builder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, receive_message)
    )

    await application.initialize()
    await application.start()
    await application.updater.start_polling()

def start_bot():
    import asyncio
    asyncio.run(run_bot())

if __name__ == "__main__":
    threading.Thread(target=start_bot, daemon=True).start()

    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
