import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# Constants
BOT_TOKEN = os.getenv("BOT_TOKEN", "8630253358:AAHQuDw1Kob4Wjn_X-5Mi1itlPbscqt1-Uk")
# In production, this should be your ngrok url or actual domain
WEB_APP_URL = os.getenv("WEB_APP_URL", "https://your-ngrok-url.ngrok-free.app")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    
    # Create the Web App button
    keyboard = [
        [InlineKeyboardButton("📱 Ilovani ochish", web_app=WebAppInfo(url=WEB_APP_URL))]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    welcome_message = (
        f"Salom, {user.first_name}! 🍔\n\n"
        "Gaburger restoraniga xush kelibsiz.\n"
        "Buyurtmalarni boshqarish va menuni ko'rish uchun quyidagi tugmani bosing."
    )
    
    await update.message.reply_text(
        welcome_message,
        reply_markup=reply_markup
    )

def main() -> None:
    """Start the bot."""
    # Create the Application and pass it your bot's token.
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # on different commands - answer in Telegram
    app.add_handler(CommandHandler("start", start))

    # Run the bot until the user presses Ctrl-C
    print(f"Bot started. Web App URL configured to: {WEB_APP_URL}")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
