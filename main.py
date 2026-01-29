import asyncio
import os
from telethon import TelegramClient
from telethon.sessions import StringSession
from flask import Flask
from threading import Thread

# --- SOZLAMALAR (Render Environment Variables orqali olinadi) ---
# Bu ma'lumotlarni Render panelida "Environment Variables" bo'limiga kiritasiz
API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
STRING_SESSION = os.getenv("STRING_SESSION", "") # Bu sessiya kodi
TARGET_GROUP = os.getenv("TARGET_GROUP", "")
MESSAGE_TEXT = os.getenv("MESSAGE_TEXT", "Salom! Bu mening reklamam.")
DELAY_SECONDS = int(os.getenv("DELAY_SECONDS", "3600"))

# --- WEB SERVER (Render o'chib qolmasligi uchun) ---
app = Flask('')

@app.route('/')
def home():
    return "Bot status: Faol va ishlamoqda! (24/7)"

def run_flask():
    # Render portni 10000 qilib belgilaydi
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run_flask)
    t.daemon = True
    t.start()

# --- BOT LOGIKASI ---
async def start_bot():
    if not STRING_SESSION:
        print("XATO: STRING_SESSION topilmadi! Render sozlamalarini tekshiring.")
        return

    # Tayyor sessiya kodi bilan ulanish (Login shart emas)
    client = TelegramClient(StringSession(STRING_SESSION), API_ID, API_HASH)
    
    try:
        await client.connect()
        if not await client.is_user_authorized():
            print("XATO: Sessiya muddati o'tgan yoki noto'g'ri!")
            return

        print("Bot Render platformasida muvaffaqiyatli ishga tushdi!")

        while True:
            try:
                print(f"Xabar yuborilmoqda: {TARGET_GROUP}")
                await client.send_message(TARGET_GROUP, MESSAGE_TEXT)
                print("Xabar yuborildi!")
                # Belgilangan vaqt kutiladi
                await asyncio.sleep(DELAY_SECONDS)
            except Exception as e:
                print(f"Xabar yuborishda xato: {e}")
                await asyncio.sleep(60) # Xato bo'lsa 1 daqiqa kutish
                
    except Exception as e:
        print(f"Ulanishda xato: {e}")

if __name__ == '__main__':
    keep_alive() # Flask serverni yoqish (UptimeRobot uchun)
    asyncio.run(start_bot())

