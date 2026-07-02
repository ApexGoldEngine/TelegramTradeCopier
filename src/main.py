from telethon import TelegramClient, events
from dotenv import load_dotenv
from pathlib import Path
import os
import sys
from src.trade_monitor import add_trade

sys.path.append(str(Path(__file__).resolve().parent.parent))

from config.providers import ALLOWED_GROUPS
from src.classifier import classify_message
from src.parser import parse_signal
from src.trade_builder import create_trade_object
from src.mt5_manager import connect_mt5, shutdown_mt5

dotenv_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path)

api_id = int(os.getenv("TELEGRAM_API_ID"))
api_hash = os.getenv("TELEGRAM_API_HASH")
phone = os.getenv("TELEGRAM_PHONE")

client = TelegramClient("sessions/trade_copier", api_id, api_hash)


@client.on(events.NewMessage)
async def handler(event):
    chat = await event.get_chat()
    group_name = getattr(chat, "title", "Unknown")
    message = event.raw_text

    if group_name not in ALLOWED_GROUPS:
        return

    message_type = classify_message(message)


    if message_type == "IGNORE":
        return

    print("\n==============================")
    print("Group:", group_name)
    print("Message type:", message_type)
    print("Message:")
    print(message)

    if message_type == "NEW_TRADE_SIGNAL":

    signal = parse_signal(message)

    trade = create_trade_object(group_name, signal)

    print("\nParsed Signal")
    print(signal)

    print("\nTrade Object")
    print(trade)

    add_trade(trade)


async def main():
    me = await client.get_me()

    print(f"Logged in as: {me.first_name}")

    if not connect_mt5():
        print("Failed to connect to MT5.")
        return

    print("Listening for selected signal groups...")


try:
    with client:
        client.start(phone=phone)
        client.loop.run_until_complete(main())
        client.run_until_disconnected()
finally:
    shutdown_mt5()