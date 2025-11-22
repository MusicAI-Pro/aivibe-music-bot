from flask import Flask, request
import telebot
import os
import requests
import json
from telebot import types

app = Flask(__name__)

# БЕЗОПАСНОЕ ПОЛУЧЕНИЕ ТОКЕНОВ ИЗ HEROKU
BOT_TOKEN = os.environ.get('BOT_TOKEN')
YOOKASSA_TOKEN = os.environ.get('YOOKASSA_TOKEN')

if not BOT_TOKEN:
    raise ValueError("❌ BOT_TOKEN не найден! Настройте в Heroku Config Vars")

bot = telebot.TeleBot(BOT_TOKEN)

# БАЗА ДАННЫХ
users_db = {}

# КЛАВИАТУРЫ
def create_main_keyboard():
    keyboard = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    buttons = ['🎵 Создать песню', '🎸 Выбрать стиль', '💫 Мои треки', 
               '👥 Пригласить друга', '💰 Баланс', '⚙️ Настройки']
    keyboard.add(*[types.KeyboardButton(btn) for btn in buttons])
    return keyboard

# ПРИВЕТСТВИЕ
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = """🤖 **AIVIBE MUSIC - ВАШ AI КОМПОЗИТОР!** 🎵

✨ Превращаю ваши идеи в музыкальные шедевры!
🎭 Умный подбор стиля под любую историю
🎤 Бесплатное демо 30 секунд перед покупкой
💫 Профессиональное качество звука

👇 **ВЫБЕРИТЕ ДЕЙСТВИЕ:**"""
    
    bot.send_message(message.chat.id, welcome_text, reply_markup=create_main_keyboard())

@app.route('/')
def home():
    return "🤖 AIVibe Music Bot is running! 🎵"

@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return 'OK'
    return 'Error'

if __name__ == '__main__':
    # Автоматическая настройка вебхука
    webhook_url = f"https://{os.environ.get('HEROKU_APP_NAME', 'aivibe-music')}.herokuapp.com/webhook"
    bot.remove_webhook()
    bot.set_webhook(url=webhook_url)
    print(f"✅ Вебхук установлен: {webhook_url}")
    
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))