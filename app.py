from flask import Flask, request, jsonify
import telebot
import os
import logging

# Детальное логирование
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)

BOT_TOKEN = os.environ.get('BOT_TOKEN', '8566712368:AAFYu2qC4tWTZIWRxycXo0S5h_ViqDCzZnk')
bot = telebot.TeleBot(BOT_TOKEN)

logger.info("🎵 AIVibe Bot initialized!")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    try:
        logger.info(f"👤 Received /start from {message.chat.id}")
        welcome_text = """🤖 **AIVIBE MUSIC - ВАШ AI КОМПОЗИТОР!** 🎵

✨ Превращаю ваши идеи в музыкальные шедевры!
🎭 Умный подбор стиля под любую историю
🎤 Бесплатное демо 30 секунд перед покупкой
💫 Профессиональное качество звука

👇 **ВЫБЕРИТЕ ДЕЙСТВИЕ:**"""
        
        bot.send_message(message.chat.id, welcome_text)
        logger.info("✅ Welcome message sent!")
    except Exception as e:
        logger.error(f"💥 Error sending message: {e}")

@app.route('/')
def home():
    return "🤖 AIVibe Music Bot is running! 🎵"

# ВАЖНО: Webhook должен быть на корневом URL или правильном пути
@app.route('/webhook', methods=['POST', 'GET'])
def webhook():
    try:
        logger.info("📥 Webhook called")
        
        if request.method == 'GET':
            logger.info("🔍 GET request - webhook is alive")
            return jsonify({"status": "webhook is ready"})
        
        # POST request from Telegram
        if request.headers.get('content-type') == 'application/json':
            json_string = request.get_data().decode('utf-8')
            logger.info(f"📨 Received update: {json_string[:200]}...")
            
            update = telebot.types.Update.de_json(json_string)
            bot.process_new_updates([update])
            
            logger.info("✅ Update processed successfully!")
            return 'OK'
        else:
            logger.warning("❌ Wrong content-type")
            return 'Error: Wrong content-type', 400
            
    except Exception as e:
        logger.error(f"💥 Webhook error: {e}")
        return f'Error: {str(e)}', 500

# Альтернативный маршрут для теста
@app.route('/test', methods=['GET'])
def test():
    return jsonify({"status": "ok", "message": "Test route works!"})

if __name__ == '__main__':
    logger.info("🚀 Starting AIVibe Bot...")
    port = int(os.environ.get('PORT', 5000))
    
    # Для Heroku автоматически настраиваем вебхук
    if 'DYNO' in os.environ:
        webhook_url = f"https://aivibe-music.herokuapp.com/webhook"
        logger.info(f"🌐 Setting webhook to: {webhook_url}")
        try:
            bot.remove_webhook()
            bot.set_webhook(url=webhook_url)
            logger.info("✅ Webhook set successfully!")
        except Exception as e:
            logger.error(f"❌ Failed to set webhook: {e}")
    
    app.run(host='0.0.0.0', port=port)
