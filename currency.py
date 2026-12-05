import telebot
import requests
from telebot import types 

BOT_TOKEN = '8162657502:AAEb-NVpOrQoB4rw7faOiRdGiccYL16Db54'
API_KEY = 'c34bb41c5c85ccc405478098'
bot = telebot.TeleBot(BOT_TOKEN)

currencies = ['USD','EUR','RUB','KZT','CNY','BYN','TRY','GBP']
user_data = {}

def get_exchange_rate(base_currency, target_currency):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        rates = data.get('conversion_rates', {})
        return rates.get(target_currency)
    return None

@bot.message_handler(commands=['start', 'help'])
def start(msg): 
    bot.send_message(msg.chat.id, "Привет! Для конвертации используй /convert")
@bot.message_handler(commands=['convert']) 
def ask_amount(msg): 
    bot.send_message(msg.chat.id, "Введите сумму:")
    bot.register_next_step_handler(msg, step_amount)
def step_amount(msg):
    try:
        user_data[msg.chat.id] = {'amount': float(msg.text.replace(',', '.'))}
        kb = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
        kb.add(*currencies)
        bot.send_message(msg.chat.id, "Выберите исходную валюту:", reply_markup=kb)
        bot.register_next_step_handler(msg, step_base)
    except ValueError:
        bot.send_message(msg.chat.id, "Ошибка! Введите число заново через /convert")
def step_base(msg):
    user_data[msg.chat.id]['base'] = msg.text.upper()
    kb = types.ReplyKeyboardMarkup(one_time_keyboard=True, resize_keyboard=True)
    kb.add(*[c for c in currencies if c != msg.text.upper()])
    bot.send_message(msg.chat.id, "Выберите целевую валюту:", reply_markup=kb)
    bot.register_next_step_handler(msg, step_target)
def step_target(msg):
    data = user_data.get(msg.chat.id, {})
    base, target = data.get('base'), msg.text.upper()
    res = requests.get(f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base}").json()
    rate = res.get('conversion_rates', {}).get(target)
    if rate:
        total = data['amount'] * rate
        bot.send_message(msg.chat.id, f"{data['amount']} {base} = {total:.2f} {target}", reply_markup=types.ReplyKeyboardRemove())
    else:
        bot.send_message(msg.chat.id, "Ошибка получения курса.")
bot.polling(none_stop=True)
