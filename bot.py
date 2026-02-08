import logging
import re

from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

import config

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(message)s",
    level=logging.INFO,
)
log = logging.getLogger(__name__)

# Patterns
# Matches "MULTI BUY" anywhere in the text (case-insensitive)
MULTI_BUY_RE = re.compile(r"multi\s+buy", re.IGNORECASE)
# Matches "2 wallets bought" / "5 wallet bought" etc. and captures the count
WALLETS_BOUGHT_RE = re.compile(r"(\d+)\s+wallets?\s+bought", re.IGNORECASE)


def parse_message(text: str) -> str | None:
    """Return the contract address if the message matches, else None."""
    has_multi_buy = MULTI_BUY_RE.search(text) is not None
    wallets_match = WALLETS_BOUGHT_RE.search(text)

    if not has_multi_buy and not wallets_match:
        return None

    # Check wallet count threshold
    if wallets_match:
        wallet_count = int(wallets_match.group(1))
        if wallet_count < config.MIN_WALLETS:
            log.info("Skipped: wallet count %d < threshold %d", wallet_count, config.MIN_WALLETS)
            return None

    # Extract contract address from the last non-empty line
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    if not lines:
        return None

    contract_address = lines[-1]

    # Basic sanity: Solana addresses are base58, 32-44 chars, alphanumeric
    if not re.fullmatch(r"[1-9A-HJ-NP-Za-km-z]{32,44}", contract_address):
        log.warning("Last line doesn't look like a valid address: %s", contract_address)
        return None

    return contract_address


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    msg = update.effective_message
    if not msg or not msg.text:
        return

    contract_address = parse_message(msg.text)
    if not contract_address:
        return

    log.info("Detected contract address: %s", contract_address)

    try:
        await context.bot.send_message(chat_id=config.DEST_CHAT_ID, text=contract_address)
        log.info("Forwarded to %s", config.DEST_CHAT_ID)
    except Exception:
        log.exception("Failed to send to destination chat %s", config.DEST_CHAT_ID)


def main() -> None:
    log.info(
        "Starting bot — source=%s dest=%s min_wallets=%d",
        config.SOURCE_CHAT_ID,
        config.DEST_CHAT_ID,
        config.MIN_WALLETS,
    )

    app = ApplicationBuilder().token(config.BOT_TOKEN).build()

    # Only listen to messages from the source group
    app.add_handler(
        MessageHandler(
            filters.Chat(config.SOURCE_CHAT_ID) & filters.TEXT & ~filters.COMMAND,
            handle_message,
        )
    )

    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
