import requests
import telebot
import json
from telebot import types

TOKEN = "8583216533:AAGbucw7gVTJ9Ks7d-OrEmJiVGFSZ8QhP0g"
bot = telebot.TeleBot(TOKEN)

# تابع گرفتن فال از API
def get_fal():
    url = "https://hafez-dxle.onrender.com/fal"
    response = requests.get(url)
    data = response.json()
    GHnum = data["id"]
    fall_name = data["title"]
    fall = data["interpreter"]

    text = f"""
✨ {fall_name} ✨
📜 غزل شماره {GHnum}

{fall}
"""
    return text

# تابع ذخیره کاربر
def save_user(user):
    try:
        with open("users.json", "r", encoding="utf-8") as f:
            content = f.read().strip()
            users = json.loads(content) if content else []  # اگر خالی بود، لیست خالی
    except (FileNotFoundError, json.JSONDecodeError):
        users = []

    if not any(u["id"] == user["id"] for u in users):
        users.append(user)
        with open("users.json", "w", encoding="utf-8") as f:
            json.dump(users, f, ensure_ascii=False, indent=2)
        print(f"✅ کاربر جدید ذخیره شد: {user['first_name']} {user.get('last_name', '')}")
    else:
        print(f"⚠️ کاربر {user['id']} از قبل وجود دارد.")

# هندلر شروع
@bot.message_handler(commands=['start'])
def start(message):
    user_info = {
        "id": message.from_user.id,
        "first_name": message.from_user.first_name,
        "last_name": message.from_user.last_name,
        "username": message.from_user.username
    }
    save_user(user_info)

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_fal = types.KeyboardButton("🔮 فال من")
    markup.add(btn_fal)

    bot.send_message(
        message.chat.id,
        f"سلام {message.from_user.first_name} 😎\nخوش اومدی به ربات حافظ!",
        reply_markup=markup
    )

# هندلر دکمه فال
@bot.message_handler(func=lambda msg: msg.text == "🔮 فال من")
def send_fal(message):
    bot.send_message(message.chat.id, "در حال گرفتن فال از حافظ... ⏳")
    fal_text = get_fal()
    bot.send_message(message.chat.id, fal_text)

bot.polling()
