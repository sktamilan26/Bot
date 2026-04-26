import asyncio
from datetime import datetime

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters
)

# =====================================
# CONFIG
# =====================================

TOKEN = "8611980454:AAGTu7AFyYe8hvS61o1qPBCd-oqzEmkMfTs"

CHANNEL_ID = -1003881339379


# =====================================
# PREMIUM WELCOME MESSAGE
# =====================================

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):

    for user in update.message.new_chat_members:

        text = f"""
╔═══ 🔥 WELCOME 🔥 ═══╗

👋 Hello {user.full_name}

✨ Welcome To Our Premium Channel

🚀 Daily Updates
💸 Earning Tricks
🎬 Viral Content

❤️ Stay Active & Enjoy

╚══════════════════╝
"""

        await update.message.reply_text(text)


# =====================================
# AUTO TIME POST EVERY 2 MINUTES
# =====================================

async def auto_post(app):

    while True:

        # Current Time
        current_time = datetime.now().strftime("%I:%M %p")

        text = f"""
╔══ ⏰ LIVE TIME UPDATE ⏰ ══╗

🕒 Current Time:
{current_time}

🔥 Stay Active Everyone
🚀 Premium Content Loading...

╚══════════════════════╝
"""

        await app.bot.send_message(
            chat_id=CHANNEL_ID,
            text=text
        )

        # WAIT 2 MINUTES
        await asyncio.sleep(120)


# =====================================
# MAIN
# =====================================

async def main():

    app = ApplicationBuilder().token(TOKEN).build()

    # Welcome Message
    app.add_handler(
        MessageHandler(
            filters.StatusUpdate.NEW_CHAT_MEMBERS,
            welcome
        )
    )

    print("🔥 BOT RUNNING 🔥")

    await app.initialize()

    await app.start()

    await app.updater.start_polling()

    # START AUTO POST LOOP
    asyncio.create_task(auto_post(app))

    while True:
        await asyncio.sleep(1)


asyncio.run(main())
