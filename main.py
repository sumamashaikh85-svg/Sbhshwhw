# file: welcome_bot.py
# Install: pip install python-telegram-bot --upgrade

import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes, CommandHandler

# ---- Put your bot token here ----
BOT_TOKEN = "8170735133:AAH6vVj3nUXs22FlRFz260IlHLFmfI4doTs"
# ---------------------------------

# Your channel link
CHANNEL_LINK = "https://t.me/sourcecodesfectory"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# /start command (private chat)
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! I will send a welcome message when someone joins your group."
    )

# When a new member joins the group
async def welcome_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    new_members = update.message.new_chat_members
    for member in new_members:
        name = member.full_name or "Friend"
        welcome_text = (
            f"👋 Welcome {name}!\n\n"
            "You joined our group where we share hacks, premium apps and paid apps for free.\n\n"
            f"📢 Please join our telegram channel: {CHANNEL_LINK}\n\n"
            "Enjoy your stay!"
        )

        try:
            await update.message.reply_text(welcome_text)
        except Exception as e:
            logger.error("Error sending welcome message: %s", e)

# Simple command to check bot is running
async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot is working! ✅")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("ping", ping))

    # Detect new members
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome_new_member))

    print("Bot is running... Press Ctrl+C to stop")
    app.run_polling()

if __name__ == "__main__":
    main()