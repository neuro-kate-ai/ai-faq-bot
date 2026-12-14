"""Telegram bot that answers customer questions using your FAQ, powered by Claude.

Put everything the bot may say about your business into faq.md.
If the answer is not in the FAQ, the bot says so and offers to connect a human.
"""
import logging
import os
from pathlib import Path

import anthropic
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

load_dotenv()
BOT_TOKEN = os.environ["BOT_TOKEN"]
MODEL = os.environ.get("MODEL", "claude-haiku-5-5")
ADMIN_ID = int(os.environ.get("ADMIN_ID") or "0")
FAQ = Path(__file__).with_name("faq.md").read_text(encoding="utf-8")
MAX_HISTORY = 6  # last messages kept per user

SYSTEM = f"""You are a friendly assistant of a small business. Answer customers' questions
using ONLY the information below. Keep answers short (2-4 sentences), in the customer's language.
If the answer is not in the information, say you don't know and suggest to write to a human
(reply with the word HUMAN at the very end of your message in that case). Never invent prices or dates.

=== BUSINESS INFORMATION ===
{FAQ}"""

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
logging.basicConfig(level=logging.INFO)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data["history"] = []
    await update.message.reply_text("Hi! Ask me anything about our services, prices or working hours.")


async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    history = context.user_data.setdefault("history", [])
    history.append({"role": "user", "content": update.message.text})
    del history[:-MAX_HISTORY]
    try:
        reply = client.messages.create(model=MODEL, max_tokens=400, system=SYSTEM, messages=history)
        text = reply.content[0].text.strip()
    except Exception:
        logging.exception("Claude request failed")
        await update.message.reply_text("Sorry, something went wrong. Please try again later.")
        return
    history.append({"role": "assistant", "content": text})
    if text.endswith("HUMAN"):
        text = text[: -len("HUMAN")].strip()
        if ADMIN_ID:
            user = update.effective_user
            await context.bot.send_message(
                ADMIN_ID, f"Customer needs a human: {user.full_name} (@{user.username})\n> {update.message.text}")
            text += "\n\nI've passed your question to our team, they will contact you."
    await update.message.reply_text(text)


def main() -> None:
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, answer))
    app.run_polling()


if __name__ == "__main__":
    main()
