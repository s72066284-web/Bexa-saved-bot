
import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "👋 Salom! Bexa Saved Botga xush kelibsiz!\n\n"
        "📥 Video havolasini yuboring."
    )

@bot.message_handler(func=lambda message: True)
def receive_link(message):
    url = message.text.strip()

    if url.startswith("https://") or url.startswith("http://"):
        bot.reply_to(message, "🔎 Havola qabul qilindi! Tekshirilmoqda...")
    else:
        bot.reply_to(message, "❌ Iltimos, video havolasini yuboring.")

bot.infinity_polling()
