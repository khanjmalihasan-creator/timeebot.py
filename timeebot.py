from telethon import TelegramClient
from telethon.tl.functions.account import UpdateProfileRequest
import asyncio
from datetime import datetime
import pytz
import os

api_id = int(os.environ["API_ID"])
api_hash = os.environ["API_HASH"]

client = TelegramClient("self", api_id, api_hash)

async def main():
    await client.start()
    while True:
        tz = pytz.timezone("Asia/Tehran")
        now = datetime.now(tz).strftime("%H:%M")

        await client(UpdateProfileRequest(
            first_name=now
        ))

        await asyncio.sleep(60)  # هر ۱ دقیقه

with client:
    client.loop.run_until_complete(main())
  
