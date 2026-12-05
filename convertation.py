import telebot
import requests

BOT_TOKEN = '8814821101:AAEvl-gZDXbhi0EryIR9XCw2TjPmhMA3wVc'
API_KEY = 'c34bb41c5c85ccc405478098'

bot = telebot.TeleBot(BOT_TOKEN)


def get_exchange_rate(base_currency, target_currency):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base_currency}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        rates = data.get('conversion_rates', {})
        return rates.get(target_currency)
    return None


@bot.message_handler(commands=['start', 'help'])
def send_help(message):
    keyboard = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add('USD KZT', 'EUR KZT', 'RUB KZT')
    
    text = (
        "Как пользоваться ботом:\n"
        "1. Введите валюты без суммы (например: USD KZT)\n"
        "2. Или введите сумму и валюты (например: 100 USD KZT)\n"
        "3. Или выберите пару на кнопках ниже:"
    )
    bot.send_message(message.chat.id, text, reply_markup=keyboard)


@bot.message_handler(func=lambda message: True)
def convert(message):
    words = message.text.upper().split()
    
    if len(words) == 2:
        base, target = words[0], words[1]
        amount = 1.0
    elif len(words) == 3:
        try:
            amount = float(words[0].replace(',', '.'))
            base, target = words[1], words[2]
        except ValueError:
            bot.send_message(message.chat.id, "Первое значение должно быть числом (например: 100 USD KZT)")
            return
    else:
        bot.send_message(message.chat.id, "Пример ввода: USD KZT или 100 USD KZT")
        return

    rate = get_exchange_rate(base, target)
    
    if rate:
        result = amount * rate
        bot.send_message(message.chat.id, f"{amount} {base} = {result:.2f} {target}")
    else:
        bot.send_message(message.chat.id, "Ошибка! Проверьте правильность написания валют.")

bot.polling(none_stop=True)
