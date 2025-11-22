from flask import Flask, request, jsonify
import telebot
import os
import requests
import json
from telebot import types

app = Flask(__name__)

# ТОКЕНЫ ИЗ HEROKU
BOT_TOKEN = os.environ.get('BOT_TOKEN', '8566712368:AAFYu2qC4tWTZIWRxycXo0S5h_ViqDCzZnk')
YOOKASSA_TOKEN = os.environ.get('YOOKASSA_TOKEN', 'live_V_UIQFJhe7KhtlW6kugwFuQWq7ZjEZiKTP1ef6Tuqpw')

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

# ГЛАВНАЯ СТРАНИЦА
@app.route('/')
def home():
    return "🤖 AIVibe Music Bot is running! 🎵"

# ВЕБХУК ДЛЯ TELEGRAM
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return 'OK'
    else:
        return 'Error'

# ПРОВЕРКА ЗДОРОВЬЯ
@app.route('/health')
def health():
    return jsonify({"status": "ok", "bot": "running"})

# ЗАПУСК
if __name__ == '__main__':
    print("🚀 Запуск AIVibe Music Bot...")
    
    # Для Heroku
    if 'DYNO' in os.environ:
        port = int(os.environ.get('PORT', 5000))
        print(f"🌐 Heroku запуск на порту: {port}")
        app.run(host='0.0.0.0', port=port)
    else:
        # Локальный запуск
        print("🤖 Локальный запуск...")
        bot.polling()
