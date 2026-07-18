from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, ContextTypes, filters
)

BOT_TOKEN = "8274019377:AAFZIAwthQ6bViqRE8Vrh-31lM3s5_vRPFg"
GROUP_LINK = "https://t.me/YourGroup"
CHANNEL_LINK = "https://t.me/YourChannel"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 Join Telegram Group", url=GROUP_LINK)],
        [InlineKeyboardButton("📺 Visit Channel", url=CHANNEL_LINK)],
        [
            InlineKeyboardButton("ℹ️ About", callback_data="about"),
            InlineKeyboardButton("❓ Help", callback_data="help")
        ]
    ]
    await update.message.reply_text(
        "👋 Welcome to GAMEZ RESPAWN!\n\n"
        "Just send me a message like:\n"
        "hi, group, channel, latest video, free fire, bgmi, thanks...",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    if q.data == "about":
        text = "🤖 GAMEZ RESPAWN Bot\nGame updates, download links and support."
    elif q.data == "help":
        text = "💡 Type your questions in chat.\nExample: hi, group, channel, free fire."
    else:
        return

    await q.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup(
            [[InlineKeyboardButton("🏠 Home", callback_data="home")]]
        ) if False else None
    )

RESPONSES = {
    "hi":"👋 Hello! Welcome to GAMEZ RESPAWN.",
    "hello":"👋 Hello! Welcome to GAMEZ RESPAWN.",
    "hey":"👋 Hello! Welcome to GAMEZ RESPAWN.",
    "hai":"👋 Hello! Welcome to GAMEZ RESPAWN.",
    "thanks":"❤️ You're welcome!",
    "thank you":"❤️ You're welcome!",
    "bye":"👋 See you again!",
    "group":f"📢 Join our group:\n{GROUP_LINK}",
    "channel":f"📺 Join our channel:\n{CHANNEL_LINK}",
    "latest video":"🎥 Check our latest uploads on Instagram and Telegram.",
    "download":"📥 Game download links are shared in our Telegram Channel.",
    "free fire":"🔥 Free Fire updates are posted regularly.",
    "bgmi":"🎮 BGMI updates are available in the channel.",
    "gta":"🚗 GTA content is available.",
    "minecraft":"⛏️ Minecraft content is available.",
    "instagram":"📷 Follow GAMEZ RESPAWN on Instagram.",
    "admin":"👨‍💻 Contact the admin through the Telegram group.",
    "help":"Type: hi, group, channel, latest video, free fire, bgmi, gta, minecraft."
}

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower().strip()

    for key, value in RESPONSES.items():
        if key in text:
            await update.message.reply_text(value)
            return

    await update.message.reply_text(
        "🤖 Sorry, I don't understand that yet.\nTry: hi, group, channel, latest video, download."
    )

app = Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(buttons))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

print("✅ Bot is running...")
app.run_polling()
