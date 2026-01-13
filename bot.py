import telebot

BOT_TOKEN = "8304628992:AAEjYWspK6TBqRcQ_Fw2bCdpJ-zhXNjfJn0"
OWNER_ID = 7707237527   # jo tum use kar rahe ho

bot = telebot.TeleBot(BOT_TOKEN)

# /start command ka reply
@bot.message_handler(commands=['start'])
def start_msg(message):
    bot.reply_to(
        message,
        "🙏 Hello!\n\n"
        "Aapka message owner tak pahucha diya jayega.\n"
        "Kripya apna message likhiye 👇"
    )

# baaki sab messages owner ko forward
@bot.message_handler(func=lambda message: True)
def forward_all(message):
    if message.text != "/start":
        try:
            bot.forward_message(
                OWNER_ID,
                message.chat.id,
                message.message_id
            )
        except:
            pass

print("Bot is running...")
bot.infinity_polling()
