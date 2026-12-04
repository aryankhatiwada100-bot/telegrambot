from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
from dotenv import load_dotenv
import os
import sys

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text("Hello! I am your bot.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text("I am a bot. Send me a message to chat.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(update.effective_message.text)

def main():
    if not TOKEN:
        print(
            "Error: TELEGRAM_BOT_TOKEN is not set. "
            "Add it to the .env file and try again.",
            file=sys.stderr,
        )
        return 1

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('help', help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("Bot is starting...")
    app.run_polling()
    return 0

if __name__ == '__main__':
    raise SystemExit(main())