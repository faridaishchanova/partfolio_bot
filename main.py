import telebot
from telebot import types
from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN, parse_mode=None)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Men haqimda")
    btn2 = types.KeyboardButton("Loyihalarim")
    btn3 = types.KeyboardButton("Bog'lanish")
    btn4 = types.KeyboardButton("Bilimlarim")
    keyboard.add(btn1, btn2)
    keyboard.add(btn3, btn4)
    text = "Assalom alaykum, men Ishchanova Farida. \nBu mening portfolio botim. \nQuyidagi bo'limlardan birini tanlang"

    bot.send_message(message.chat.id, text, reply_markup=keyboard)

@bot.message_handler(func=lambda m: m.text == "Men haqimda")
def aboutme_handler(message):
    text = "Men Ishchanova Farida"
    
    bot.send_message(message.chat.id, text)

@bot.message_handler(func=lambda m: m.text == "Loyihalarim")
def projects_handler(message):
 text = """# Loyihalarim

 ## 1. Kirill ↔ Lotin otkazuvchi bot
 [Bot](https://t.me/iwchovaa_bot)

 Matnlarni Kirill yozuvidan Lotin yozuviga va Lotin yozuvidan Kirill yozuviga avtomatik ogiruvchi Telegram bot.
 """
    
 bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(func=lambda m: m.text == "Bog'lanish")
def contact_handler(message):   
    text = "aloqa uchun quyidagi platformalardan birini tanlang"

    keyboard = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton("Instagram", url="https://www.instagram.com/iwchnva_/")
    btn2 = types.InlineKeyboardButton("Telegram", url="https://t.me/ishchnva_o1")
    keyboard.add(btn1, btn2)
    
    bot.send_message(message.chat.id, text, reply_markup=keyboard)


@bot.message_handler(func=lambda m: m.text == "Bilimlarim")
def skills_handler(message):
    text = "Men HTML, CSS, tillarini bilaman.Hozirda ingliz tilini o'rganmoqdaman"
    
    bot.send_message(message.chat.id, text)
	
bot.infinity_polling()

