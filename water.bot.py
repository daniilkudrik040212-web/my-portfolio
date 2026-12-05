import telebot 

BOT_TOKEN = '8995812881:AAG5oJoX_8TBA-hcRltY6w6trIFYvsvuzEo'
bot = telebot.TeleBot(BOT_TOKEN)

Goal_Water = 2000

user_reminders = {}
user_water = {}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    text = ("привет я бот для отслеживания водной нормы\n""команды:\n""/septeminder n - устоновить напоминание каждые n часов\n""/drank x - записать сколько выпил воды(в мл,например:/drank 300)\n""/status - узнать сколкьо воды нужно еще выпить за день")
    bot.reply_to(message, text)

@bot.message_handler(commands=['setreminder'])
def set_reminder(message):
    try:
        hours = int(message.text.split()[1])
        user_reminders[message.chat.id] = hours
        bot.reply_to(message, f"напоминания установлены каждые {hours} часа,не забудь выпить стакан воды")
    except(IndexError,ValueError):
        bot.reply_to(message,"укажите число часов.Пример: /setreminder 2")

@bot.message_handler(commands=['drank'])
def record_water(message):
    try:
        amount = int(message.text.split()[1])
        user_id = message.chat.id 
        user_water[user_id]=user_water.get(user_id, 0) + amount 
        total = user_water[user_id]
        if total >= Goal_Water:
            bot.reply_to(message, f"отлично вы выпили {total} мл.Дневная норма ({Goal_Water}мл)достигнута.")
        else:
            bot.reply_to(message, f"записано {amount}мл. всего за день: {total}/{Goal_Water}мл.")
    except (IndexError,ValueError):
        bot.reply_to(message, "укажите количество воды в мл.Пример: /drank 300")

@bot.message_handler(commands=['status'])
def check_status(message):
    user_id = message.chat.id
    drank = user_water.get(user_id, 0)
    remaining = GoalWater - drank

    if remaining <= 0:
        bot.reply_to(message, f"вы уже выполнили норму.Выпито: {drank} мл.")
    else:
        bot.rely_to(message, f"вы выпили {drank} мл.Осталось выпить : {remaining} мл до норма {Goal_Water} мл.")

bot.polling(none_stop=True)
