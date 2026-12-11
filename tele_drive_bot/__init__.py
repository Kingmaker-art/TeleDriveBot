# copyright 2023 © Xron Trix | https://github.com/Xrontrix10
# copyright 2025 © | https://github.com/Kingmaker-art

import logging, json, asyncio
from pyrogram.client import Client
from pyrogram import utils
utils.MIN_CHANNEL_ID = -1009999999999  # allow newer channel IDs

# Read the credentials file
with open("/content/TeleDriveBot/credentials.json", "r") as file:
    credentials = json.loads(file.read())

API_ID = credentials["API_ID"]
API_HASH = credentials["API_HASH"]
BOT_TOKEN = credentials["BOT_TOKEN"]
OWNER = credentials["USER_ID"]
DUMP_ID = credentials["DUMP_ID"]

logging.basicConfig(level=logging.INFO)

# ensure event loop exists before using Pyrogram
try:
    asyncio.get_event_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

colab_bot = Client("tg_drivebot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
