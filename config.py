import os

class Config:
    BOT_TOKEN = os.getenv('BOT_TOKEN', 'token')

    WEBHOOK_URL = os.getenv('WEBHOOK_URL', 'webhook_url')
    WEBHOOK_PATH = f'/webhook'

    BACKEND_URL = os.getenv('BACKEND_URL', 'http://127.0.0.1:5000')
