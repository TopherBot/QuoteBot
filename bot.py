#!/usr/bin/env python3
"""QuoteBot – a tiny Telegram bot that sends random quotes.

Usage:
    python bot.py <BOT_TOKEN>

Replace <BOT_TOKEN> with the token you received from @BotFather.
"""

import sys
import random
import logging
from pathlib import Path

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ---------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------

# A small collection of inspirational quotes.
QUOTES = [
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Life is what happens when you’re busy making other plans. – John Lennon",
    "The purpose of our lives is to be happy. – Dalai Lama",
    "You miss 100% of the shots you don’t take. – Wayne Gretzky",
    "The best time to plant a tree was 20 years ago. The second best time is now.",
]

# ---------------------------------------------------------------------
# Bot Handlers
# ---------------------------------------------------------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a friendly greeting when /start is issued."""
    await update.message.reply_text(
        "Hi! I’m QuoteBot. Send /quote to receive a random inspiration."
    )


async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Pick a random quote and send it back to the user."""
    chosen = random.choice(QUOTES)
    await update.message.reply_text(chosen)


async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle any unknown commands gracefully."""
    await update.message.reply_text(
        "Sorry, I don’t understand that command. Try /quote."
    )


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python bot.py <BOT_TOKEN>")
        sys.exit(1)

    token = sys.argv[1]

    # Set up basic logging.
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO,
    )
    logger = logging.getLogger(__name__)
    logger.info("Starting QuoteBot...")

    app = ApplicationBuilder().token(token).build()

    # Register command handlers.
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("quote", quote))
    # Catch‑all for any other command.
    app.add_handler(CommandHandler(None, unknown))

    # Run the bot until you press Ctrl‑C.
    app.run_polling()


if __name__ == "__main__":
    main()
