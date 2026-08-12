import os
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

api_id = int(os.environ.get('TELEGRAM_API_ID') or input('TELEGRAM_API_ID: '))
api_hash = os.environ.get('TELEGRAM_API_HASH') or input('TELEGRAM_API_HASH: ')

with TelegramClient(StringSession(), api_id, api_hash) as client:
    print('\nYour TELEGRAM_SESSION:\n')
    print(client.session.save())
