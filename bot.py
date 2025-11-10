import os
import telebot

# Bot tokenni o'zgaruvchi orqali oling
TOKEN = os.getenv("7649821640:AAGrqRfkNUXOciL7be00naz3ILDF59NmVzA")

if not TOKEN:
    print("❌ TELEGRAM_TOKEN topilmadi. Render da qo'shganingizga ishonch hosil qiling.")
    exit()

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, f"Salom {message.from_user.first_name}! Men ishlyapman ✅")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Siz yozdingiz: {message.text}")

print("🤖 Bot ishga tushdi... kutyapman...")
bot.infinity_polling()
