import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    bot_token: str
    database_path: str
    admin_ids: frozenset[int]

def load_settings() -> Settings:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("BOT_TOKEN is missing. Configure .env using .env.example.")
    raw = os.getenv("ADMIN_IDS", "").strip()
    admins = frozenset(int(x.strip()) for x in raw.split(",") if x.strip())
    return Settings(token, os.getenv("DATABASE_PATH", "shadow_vpn.sqlite3"), admins)
