# MultiBuy Monitor Bot

Telegram bot that monitors a group for "Multi Buy" alerts and forwards the contract address to a destination chat.

## How It Works

1. Bot listens to messages in a source group
2. Detects messages containing "MULTI BUY" or "X wallets bought"
3. Checks wallet count against a configurable minimum threshold (default: 2)
4. Extracts the contract address (last line of the message)
5. Sends the raw contract address to a destination chat

## Prerequisites

- Python 3.12+ (or Docker)
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- The bot must be added to the source group with message reading permissions

## Setup

### 1. Create the bot via BotFather

1. Open [@BotFather](https://t.me/BotFather) in Telegram
2. Send `/newbot`, follow the prompts
3. Copy the bot token

### 2. Get chat IDs

**Source group ID:** Add [@RawDataBot](https://t.me/RawDataBot) to your group temporarily — it will reply with the chat ID (a negative number like `-1001234567890`). Remove it after.

**Destination chat ID:** If the destination is a bot you chat with, forward a message from that chat to [@RawDataBot](https://t.me/RawDataBot), or use the same method above if it's a group.

### 3. Configure

```bash
cp .env.example .env
```

Edit `.env` with your values:

```
BOT_TOKEN=your_bot_token_here
SOURCE_CHAT_ID=-1001234567890
DEST_CHAT_ID=-1009876543210
MIN_WALLETS=2
```

### 4. Add bot to the source group

Add your bot to Group #1 and make sure it can read messages (disable privacy mode via BotFather with `/setprivacy` → Disable, if the bot needs to read all messages, not just commands).

### 5. Run

**With Docker (recommended):**

```bash
docker compose up -d
```

Check logs:

```bash
docker compose logs -f
```

**Without Docker:**

```bash
pip install -r requirements.txt
python bot.py
```

## Configuration

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `BOT_TOKEN` | Yes | — | Telegram bot token from BotFather |
| `SOURCE_CHAT_ID` | Yes | — | Chat ID of the group to monitor |
| `DEST_CHAT_ID` | Yes | — | Chat ID of the destination to forward CAs to |
| `MIN_WALLETS` | No | `2` | Minimum wallet count to trigger forwarding |
