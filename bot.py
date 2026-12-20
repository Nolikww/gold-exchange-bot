import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

COMMISSION = 10
offers = {}
deals = {}

def main_menu():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row("🪙 Купить голду", "💰 Продать голду")
    kb.row("📊 Комиссия", "📦 Мои сделки")
    kb.row("👤 Профиль")
    return kb

@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🪙 GOLD EXCHANGE\n\n"
        "Добро пожаловать на P2P-биржу Standoff 2!\n"
        "Покупай и продавай виртуальную голду.",
        reply_markup=main_menu()
    )

@bot.message_handler(func=lambda m: m.text == "💰 Продать голду")
def sell(message):
    msg = bot.send_message(
        message.chat.id,
        "Укажи количество голды для продажи:"
    )
    bot.register_next_step_handler(msg, sell_amount)

def sell_amount(message):
    try:
        amount = int(message.text)
        if amount <= 0:
            raise ValueError
        msg = bot.send_message(message.chat.id, "Укажи цену в рублях:")
        bot.register_next_step_handler(
            msg, lambda m: sell_price(m, amount)
        )
    except ValueError:
        bot.send_message(message.chat.id, "Введи положительное число.")

def sell_price(message, amount):
    try:
        price = float(message.text.replace(",", "."))
        if price <= 0:
            raise ValueError

        offers[len(offers) + 1] = {
            "seller": message.from_user.id,
            "amount": amount,
            "price": price
        }

        bot.send_message(
            message.chat.id,
            f"✅ Тестовое объявление создано!\n"
            f"Голда: {amount}\nЦена: {price} ₽"
        )
    except ValueError:
        bot.send_message(message.chat.id, "Введи корректную цену.")

@bot.message_handler(func=lambda m: m.text == "🪙 Купить голду")
def buy(message):
    if not offers:
        bot.send_message(message.chat.id, "Пока нет объявлений.")
        return

    for offer_id, offer in offers.items():
        bot.send_message(
            message.chat.id,
            f"🪙 Объявление №{offer_id}\n"
            f"Количество: {offer['amount']}\n"
            f"Цена: {offer['price']} ₽\n"
            f"Комиссия 10%: {offer['price'] * COMMISSION / 100:.2f} ₽"
        )

@bot.message_handler(func=lambda m: m.text == "📊 Комиссия")
def commission(message):
    bot.send_message(
        message.chat.id,
        f"Комиссия GOLD EXCHANGE: {COMMISSION}%"
    )

@bot.message_handler(func=lambda m: m.text == "📦 Мои сделки")
def my_deals(message):
    bot.send_message(message.chat.id, "История сделок пока пуста.")

@bot.message_handler(func=lambda m: m.text == "👤 Профиль")
def profile(message):
    bot.send_message(
        message.chat.id,
        f"👤 Ваш ID: {message.from_user.id}"
    )

bot.infinity_polling()