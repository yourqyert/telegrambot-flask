from flask import Flask, request, jsonify
from telegram import Update
from telegram.ext import Application, CommandHandler
import asyncio
import threading

from config import Config
from bot.presentation.handlers import (
    start_command,
    help_command,
    echo_command,
    save_command,
    list_command,
    fact_command,
    validate_command,
    about_command,
    custom_command
)

app = Flask(__name__)

application = (
    Application.builder()
    .token(Config.BOT_TOKEN)
    .build()
)

application.add_handler(CommandHandler("start", start_command))
application.add_handler(CommandHandler("help", help_command))
application.add_handler(CommandHandler("echo", echo_command))
application.add_handler(CommandHandler("save", save_command))
application.add_handler(CommandHandler("list", list_command))
application.add_handler(CommandHandler("fact", fact_command))
application.add_handler(CommandHandler("validate", validate_command))
application.add_handler(CommandHandler("about", about_command))
application.add_handler(CommandHandler("custom", custom_command))

@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "message": "Telegram Bot Webhook Server is running",
        "status": "OK"
    })


bot_loop = asyncio.new_event_loop()

def start_bot_loop(loop):
    asyncio.set_event_loop(loop)
    loop.run_forever()

bot_thread = threading.Thread(target=start_bot_loop, args=(bot_loop,), daemon=True)
bot_thread.start()

async def init_bot():
    await application.initialize()
    await application.start()
    await application.bot.delete_webhook()
    await application.bot.set_webhook(url=Config.WEBHOOK_URL + Config.WEBHOOK_PATH)


asyncio.run_coroutine_threadsafe(init_bot(), bot_loop).result()


@app.route(Config.WEBHOOK_PATH, methods=["POST"])
def webhook():
    try:
        json_data = request.get_json(force=True)

        update = Update.de_json(
            json_data,
            application.bot
        )

        async def process():
            await application.process_update(update)

        asyncio.run_coroutine_threadsafe(process(), bot_loop)

        return "OK", 200

    except Exception as e:
        print(f"Webhook error: {e}")
        return "ERROR", 500


if __name__ == "__main__":
    print(f"Server started: {Config.WEBHOOK_URL + Config.WEBHOOK_PATH}")
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True,
        use_reloader=False
    )