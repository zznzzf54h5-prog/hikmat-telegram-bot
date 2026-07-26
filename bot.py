import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.environ["BOT_TOKEN"]

MENU = ReplyKeyboardMarkup(
    [["🕌 Ziyorat", "🕋 Makkaga jo'nash"]],
    resize_keyboard=True
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum!\n\nKerakli bo‘limni tanlang:",
        reply_markup=MENU
    )

async def mazarot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🕌 Ziyorat\n\nZiyorat ma’lumotlari shu yerda ko‘rsatiladi.",
        reply_markup=MENU
    )

async def mugodara(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🕋 Makkaga jo‘nash\n\nJo‘nash ma’lumotlari shu yerda ko‘rsatiladi.",
        reply_markup=MENU
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "🕌 Ziyorat":
        await mazarot(update, context)
    elif text == "🕋 Makkaga jo'nash":
        await mugodara(update, context)
    else:
        await update.message.reply_text(
            "Kerakli bo‘limni menyudan tanlang.",
            reply_markup=MENU
        )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("mazarot", mazarot))
    app.add_handler(CommandHandler("mugodara", mugodara))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, buttons))
    app.run_polling()

if __name__ == "__main__":
    main()
