# AI FAQ bot for Telegram

A Telegram bot that answers your customers' questions 24/7 using **your own FAQ**, powered by Claude.

- You describe your business once in `faq.md` (services, prices, hours, address, rules)
- The bot answers only from that text and never invents prices or dates
- If it doesn't know, it says so and forwards the question to you (set `ADMIN_ID`)
- Replies in the customer's language; remembers the last few messages of a chat
- ~80 lines of Python. A short question costs a fraction of a cent on the default small model

## Quick start

1. Create a bot in [@BotFather](https://t.me/BotFather) and copy the token.
2. Get an API key at [console.anthropic.com](https://console.anthropic.com).
3. Install and configure:

```bash
pip install -r requirements.txt
cp .env.example .env     # put BOT_TOKEN and ANTHROPIC_API_KEY into .env
python bot.py
```

4. Edit `faq.md` (the example is a hair salon) and restart the bot.

## Settings (.env)

| Variable | Meaning |
|----------|---------|
| BOT_TOKEN | Telegram bot token |
| ANTHROPIC_API_KEY | Claude API key |
| MODEL | Claude model, small and cheap by default |
| ADMIN_ID | Your Telegram user id for "needs a human" alerts (optional) |

## Want it adapted to your business?

I build custom Telegram bots and AI assistants for small business: booking, payments, CRM, knowledge base from your documents.
Write to me via the links in my GitHub profile.
