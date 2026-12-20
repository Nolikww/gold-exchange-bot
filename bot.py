import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🪙 Купить голду", "💰 Продать голду")
    markup.add("📊 Курс голды", "📦 Мои сделки")
    markup.add("👤 Мой профиль")

    bot.send_message(
        message.chat.id,
        "🪙 GOLD EXCHANGE\n\nДобро пожаловать на P2P-биржу Standoff 2!",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: True)
def menu(message):
    if message.text == "🪙 Купить голду":
        bot.send_message(message.chat.id, "🛒 Раздел покупки голды скоро появится!")
    elif message.text == "💰 Продать голду":
        bot.send_message(message.chat.id, "💰 Раздел продажи голды скоро появится!")
    elif message.text == "📊 Курс голды":
        bot.send_message(message.chat.id, "📊 Комиссия биржи: 3%")
    elif message.text == "📦 Мои сделки":
        bot.send_message(message.chat.id, "📦 У вас пока нет сделок.")
    elif message.text == "👤 Мой профиль":
        bot.send_message(message.chat.id, f"👤 Ваш ID: {message.from_user.id}")

bot.infinity_polling()