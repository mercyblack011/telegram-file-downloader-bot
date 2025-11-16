import os
import time
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes
from telegram.ext import filters

TOKEN = os.getenv("8154033375:AAEHixe3vOLHd0uGClMyfLF2xaDO-3e5rPs")  # Railway Environment Variable

if not os.path.exists("downloads"):
    os.makedirs("downloads")

downloading = {}


async def process_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id

    # Prevent multiple downloads
    if downloading.get(user_id, False):
        await update.message.reply_text("⏳ Your previous file is downloading…")
        return

    downloading[user_id] = True

    # Detect file type
    file = (
        update.message.document
        or update.message.video
        or update.message.audio
        or (update.message.photo[-1] if update.message.photo else None)
    )

    if not file:
        await update.message.reply_text("❌ Send a valid file.")
        downloading[user_id] = False
        return

    await update.message.reply_text("📥 Downloading…")

    file_id = file.file_id
    file_name = getattr(file, "file_name", f"file_{int(time.time())}")
    file_path = os.path.join("downloads", f"{user_id}_{file_name}")

    telegram_file = await context.bot.get_file(file_id)
    await telegram_file.download_to_drive(file_path)

    await update.message.reply_text(f"✔ Download complete!\n📄 {file_name}")

    downloading[user_id] = False


async def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(MessageHandler(filters.ALL, process_file))

    print("Bot running…")
    await app.run_polling()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
