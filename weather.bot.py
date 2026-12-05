import telebot
import requests
from telebot import types

bot = telebot.TeleBot('8759720449:AAHNBwHDwbea6C-kJALr8_s-q72SIsVjnBs')
API_KEY = 'f0ab7daaa34547cc891111204261209'


def get_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(
        types.KeyboardButton('Москва'),
        types.KeyboardButton('Астана')
    )
    keyboard.add(
        types.KeyboardButton('Алматы'),
        types.KeyboardButton('Лондон')
    )
    return keyboard


def get_weather(city):
    url = f'https://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}&aqi=no'

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        city_name = data['location']['name']
        temp = data['current']['temp_c']
        condition = data['current']['condition']['text']
        humidity = data['current']['humidity']
        wind_speed = data['current']['wind_kph']

        return (
            f'Погода в {city_name}:\n'
            f'Температура: {temp}°C\n'
            f'Состояние: {condition}\n'
            f'Влажность: {humidity}%\n'
            f'Ветер: {wind_speed} км/ч'
        )

    return ' Не удалось получить данные о погоде. Проверьте название города.'


# Получение прогноза на 3 дня
def get_forecast(city):
    url = (
        f'https://api.weatherapi.com/v1/forecast.json?'
        f'key={API_KEY}&q={city}&days=3&aqi=no&alerts=no'
    )

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        report = f" Прогноз погоды в {data['location']['name']}:\n\n"

        for day in data['forecast']['forecastday']:
            date = day['date']
            avg_temp = day['day']['avgtemp_c']
            condition = day['day']['condition']['text']

            report += (
                f' {date}: '
                f'{avg_temp}°C, {condition}\n'
            )

        return report

    return ' Не удалось получить прогноз погоды. Проверьте название города.'


# Команда /start
@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(
        message.chat.id,
        "Привет! \n"
        "Напиши название города или выбери город на кнопках ниже.\n\n"
        "Чтобы узнать прогноз на 3 дня, "
        "добавь слово «прогноз».\n"
        "Например: Москва прогноз",
        reply_markup=get_keyboard()
    )


@bot.message_handler(content_types=['text'])
def handle_text(message):
    text = message.text.strip()

    if 'прогноз' in text.lower():
        city = text.lower().replace('прогноз', '').strip()

        if not city:
            bot.send_message(
                message.chat.id,
                ' Укажите город. Например: Москва прогноз'
            )
            return

        result = get_forecast(city)

    else:
        result = get_weather(text)

    bot.send_message(
        message.chat.id,
        result,
        reply_markup=get_keyboard()
    )


bot.polling(none_stop=True)
