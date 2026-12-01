
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context):
    keyboard = [
        [InlineKeyboardButton("🎮 Oyun", callback_data="oyun")],
        [InlineKeyboardButton("ℹ️ Bilgi", callback_data="bilgi")],
        [InlineKeyboardButton("❓ Yardım", callback_data="yardim")],
        [InlineKeyboardButton("👤 Profil", callback_data="profil")]
    ]

    await update.message.reply_text(
        "🔥 Qrew Bot'a Hoş Geldin!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def menu(update: Update, context):
    query = update.callback_query
    await query.answer()

    messages = {
        "oyun": "🎮 Oyun menüsü yakında!",
        "bilgi": "ℹ️ Qrew Bot bilgi menüsü!",
        "yardim": "❓ Yardım için /start yaz.",
        "profil": f"👤 Kullanıcı: {query.from_user.first_name}"
    }

    await query.edit_message_text(messages.get(query.data, "Bilinmeyen işlem"))

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu))
    app.run_polling()

if __name__ == "__main__":
    main()
