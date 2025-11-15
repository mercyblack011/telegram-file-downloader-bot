from telegram.ext import Updater, MessageHandler, Filters, CallbackContext
from telegram import Update
import os
import time

TOKEN = os.getenv("8154033375:AAEHixe3vOLHd0uGClMyfLF2xaDO-3e5rPs")  # READ FROM ENV VARIABLE

if not os.path.exists("downloads"):
    os.makedirs("downloads")

downloading = {}

def process_file(update: Update, context: CallbackContext):
    user_id = update.message.from_user.id

    if downloading.get(user_id, False):
        update.message.reply_text("⏳ Your previous file is downloading…")
        return

    downloading[user_id] = True

    file = update.message.document or update.message.video or update.message.audio or update.message.photo[-1]

    if not file:
        update.message.reply_text("❌ Send a valid file.")
        downloading[user_id] = False
        return

    update.message.reply_text("📥 Downloading…")

    file_id = file.file_id
    file_name = file.file_name if hasattr(file, "file_name") else f"file_{int(time.time())}"
    file_path = os.path.join("downloads", f"{user_id}_{file_name}")

    telegram_file = context.bot.get_file(file_id)
    telegram_file.download(file_path)

    update.message.reply_text(f"✔ Download complete!\n📄 {file_name}")

    downloading[user_id] = False


def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(MessageHandler(Filters.ALL, process_file))

    updater.start_polling()
    print("Bot running…")
    updater.idle()


if __name__ == "__main__":
    main()
