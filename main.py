from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
import os

TOKEN = os.environ.get("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("⚡ LIGHT EDIT BOT ⚡\n\nPic bhej + /edit likh\n\n1. CUSTOM\n2. RANDOM\n3. BG REMOVE")

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.caption and "/edit" in update.message.caption:
        keyboard = [
            [InlineKeyboardButton("1. CUSTOM 🎨", callback_data="custom")],
            [InlineKeyboardButton("2. RANDOM 🔥", callback_data="random")],
            [InlineKeyboardButton("3. BG REMOVE ✂️", callback_data="bgremove")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text("Kya karna hai? Select kar:", reply_markup=reply_markup)
    else:
        await update.message.reply_text("Pic ke saath /edit bhi likh bhai")

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "custom":
        await query.message.reply_text("CUSTOM select kiya ✅\n\nAb bata:\n1. Naam kya likhna hai?\n2. Text kya rakhna hai?\n3. Border kaunsa?\n4. CC kaunsa?")
    elif query.data == "random":
        await query.message.reply_text("RANDOM select kiya 🔥\n\nTeri XML se best random edit bana raha hu...")
    elif query.data == "bgremove":
        await query.message.reply_text("BG REMOVE select kiya ✂️\n\nBas BG hata raha hu...")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(CallbackQueryHandler(button_click))
    print("Bot chal raha hai...")
    app.run_polling()

if __name__ == "__main__":
    main()
