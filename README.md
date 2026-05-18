# QuoteBot

A **tiny** Telegram bot that sends a random inspirational quote when you type `/quote`.

## Features
- No database – quotes are stored in‑code.
- One‑command interaction (`/quote`).
- Easy to deploy on any server or Heroku.

## Quick Start 🚀
1. **Create a bot** with BotFather on Telegram and obtain the `BOT_TOKEN`.
2. Clone the repo (or just copy the files).
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the bot:
   ```bash
   python bot.py $BOT_TOKEN
   ```
5. Open a chat with your bot and send `/quote` – enjoy!

## Dependencies
- `python-telegram-bot>=20.0`

## Customising Quotes
Edit the `QUOTES` list in `bot.py` to add or remove quotes.

## License
This project is released under the MIT License.
