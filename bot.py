"""
Telegram Auto-React Bot
------------------------
Automatically reacts to messages in a group with an emoji reaction
(the native Telegram "react" feature, not a text reply).

Setup:
1. Create a bot with @BotFather on Telegram and grab the token.
2. Add the bot to your group and give it admin rights (needed to react
   to messages sent by others — without admin, a bot can only react
   to messages that mention/reply to it, depending on group settings).
3. In BotFather, turn OFF "Group Privacy" for the bot
   (/setprivacy -> Disable) so it can see all messages, not just
   commands. If you skip this, the bot only sees commands and replies
   directed at it.
4. pip install -r requirements.txt
5. Set the TELEGRAM_BOT_TOKEN environment variable (or edit TOKEN below).
6. Run: python bot.py

Customize:
- REACTION_EMOJIS: pool of emojis the bot picks from randomly.
  Must be emojis Telegram allows as reactions (see ALLOWED note below).
- REACT_PROBABILITY: 1.0 = react to every message, 0.3 = ~30% of messages.
- Add a condition inside `handle_message` if you only want reactions on
  certain triggers (keywords, media, replies to the bot, etc).
"""

import logging
import os
import random

from telegram import Update, ReactionTypeEmoji
from telegram.ext import Application, ContextTypes, MessageHandler, filters

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "PUT-YOUR-TOKEN-HERE")

# Emojis the bot will randomly pick from. These must be from Telegram's
# allowed reaction emoji set (most common ones work; if the API rejects
# one, drop it from this list).
REACTION_EMOJIS = ["👍", "❤️", "🔥", "🎉", "😁", "🤔", "👏", "😂", "💯", "🙌"]

# Fraction of messages to react to (1.0 = every message).
REACT_PROBABILITY = 1.0

# If True, the bot will never react to its own messages (safety net;
# bots generally don't receive their own messages via this handler anyway).
IGNORE_COMMANDS = True

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Handler
# ---------------------------------------------------------------------------

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    if message is None:
        return

    # Skip commands like /start, /help, etc.
    if IGNORE_COMMANDS and message.text and message.text.startswith("/"):
        return

    if random.random() > REACT_PROBABILITY:
        return

    emoji = random.choice(REACTION_EMOJIS)

    try:
        await context.bot.set_message_reaction(
            chat_id=message.chat_id,
            message_id=message.message_id,
            reaction=[ReactionTypeEmoji(emoji=emoji)],
            is_big=False,
        )
        logger.info(
            "Reacted with %s to message %s in chat %s",
            emoji, message.message_id, message.chat_id,
        )
    except Exception as e:
        logger.error("Failed to react to message %s: %s", message.message_id, e)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    if TOKEN == "PUT-YOUR-TOKEN-HERE":
        raise SystemExit(
            "No bot token set. Set TELEGRAM_BOT_TOKEN env var or edit TOKEN in bot.py."
        )

    application = Application.builder().token(TOKEN).build()

    # React to any non-command message (text, photo, sticker, video, etc.)
    application.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_message))

    logger.info("Bot starting... press Ctrl+C to stop.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
