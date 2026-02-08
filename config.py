import os
from dotenv import load_dotenv

load_dotenv()


def _require(name: str) -> str:
    val = os.getenv(name)
    if not val:
        raise RuntimeError(f"Missing required env var: {name}")
    return val


BOT_TOKEN: str = _require("BOT_TOKEN")
SOURCE_CHAT_ID: int = int(_require("SOURCE_CHAT_ID"))
DEST_CHAT_ID: int = int(_require("DEST_CHAT_ID"))
MIN_WALLETS: int = int(os.getenv("MIN_WALLETS", "2"))
