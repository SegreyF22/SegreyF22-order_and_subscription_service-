from celery import shared_task
import telebot

BOT_TOKEN = '8083153363:AAHCOwUVlTl0QEoJ48N5OIJwk5Xylif7-JY'

@shared_task
def send_order_message(user_telegram_id, message):
    bot = telebot.TeleBot(BOT_TOKEN)
    bot.send_message(user_telegram_id, message)