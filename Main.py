import telebot
import requests
import time
import os

# GANTI DENGAN TOKEN DARI BOTFATHER LO
TOKEN = '9016058389:AAEQA-Gr0KoLpkzeRk-VmPxDE8wZ-NXJ3_c'
bot = telebot.TeleBot(9016058389:AAEQA-Gr0KoLpkzeRk-VmPxDE8wZ-NXJ3_c)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Wih, bot murban udah nyala! 🔥\nKetik /murbug <nomor_target> <jumlah> buat gas.")

@bot.message_handler(commands=['murbug'])
def murbug(message):
    try:
        # Ambil parameter dari chat (misal: /murbug 628xxx 10)
        args = message.text.split()
        if len(args) < 3:
            bot.reply_to(message, "Format salah! Pake: /murbug 628xxx 10")
            return

        target = args[1]
        jumlah = int(args[2])
        
        bot.reply_to(message, f"🚀 Mulai nembak ke {target} sebanyak {jumlah} kali...")

        # Loop buat nembak (simulasi)
        for i in range(jumlah):
            # Di sini lo bisa ganti pake logika API WA atau payload asli
            url = "https://httpbin.org/delay/1" 
            requests.get(url)
            time.sleep(1) # Jeda 1 detik
        
        bot.reply_to(message, f"✅ Murbug ke {target} selesai!")
        
    except Exception as e:
        bot.reply_to(message, f"❌ Error: {e}")

print("Bot jalan...")
bot.polling()
