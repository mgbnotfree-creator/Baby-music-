"""
config.py — All environment variables in one place.
Copy sample.env → .env and fill in your values.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ── Required ──────────────────────────────────────────────────────────────────
API_ID          = int(os.environ["API_ID"])
API_HASH        = os.environ["API_HASH"]
BOT_TOKEN       = os.environ["BOT_TOKEN"]
STRING_SESSION  = os.environ["STRING_SESSION"]
MONGO_DB_URL    = os.environ["MONGO_DB_URL"]
OWNER_ID        = int(os.getenv("OWNER_ID", "8376662515"))

# ── Branding & Links ──────────────────────────────────────────────────────────
OWNER_USERNAME   = os.getenv("OWNER_USERNAME", "AnuRAG_YADAv72").lstrip("@")
BOT_NAME         = os.getenv("BOT_NAME", "GULABO")
BOT_LINK         = os.getenv("BOT_LINK", "https://t.me/tommyspark6")
UPDATES_CHANNEL  = os.getenv("UPDATES_CHANNEL", "https://t.me/tommyspark6")
SUPPORT_GROUP    = os.getenv("SUPPORT_GROUP", "https://t.me/tommysupport8")
SOURCE_URL       = os.getenv("SOURCE_URL", "https://t.me/tommyspark6")
LOGGER_ID        = int(os.getenv("LOGGER_ID", "0"))
PING_IMG_URL     = os.getenv("PING_IMG_URL", "https://i.imgur.com/c0CtlKS.jpeg")
SESSION_NAME     = os.getenv("SESSION_NAME", "GULABO")
PORT             = int(os.getenv("PORT", 10000))

# ── Download config (cookies first, API as fallback) ─────────────────────────
API_URL   = (os.getenv("API_URL") or os.getenv("YT_API_URL") or "https://3-25-100-233.sslip.io").strip().rstrip("/")
API_KEY   = (os.getenv("API_KEY") or os.getenv("YT_API_KEY") or "ZEFRONFREE489099703779N").strip()


def _env_bool(name: str, default: bool) -> bool:
    val = os.getenv(name)
    if val is None or val.strip() == "":
        return default
    return val.strip().lower() in ("1", "true", "yes", "on")


USE_COOKIES = _env_bool("USE_COOKIES", True)
COOKIES_URL = [
    u for u in os.getenv("COOKIES_URL", "https://batbin.me/trussers").replace(",", " ").split()
    if "batbin.me" in u
]
COOKIES_DIR       = "cookies"
DOWNLOAD_DIR      = "downloads"
YT_TOKEN_TIMEOUT  = 10    # seconds — fetch download token
YT_STREAM_TIMEOUT = 900   # 15 min  — download / stream long songs

# ── Start ─────────────────────────────────────────────────────────────────────
START_PHOTOS = [
    u for u in os.getenv("START_PHOTOS", "https://i.imgur.com/c0CtlKS.jpeg").replace(",", " ").split()
    if u.strip()
]

# ── Emoji & Automatic Button Color Change ─────────────────────────────────────
PREMIUM_EMOJI        = _env_bool("PREMIUM_EMOJI", True)
AUTO_COLOR_BUTTONS   = _env_bool("AUTO_COLOR_BUTTONS", True)
AUTO_COLOR_INTERVAL  = int(os.getenv("AUTO_COLOR_INTERVAL", "12"))   # seconds
AUTO_COLOR_DURATION  = int(os.getenv("AUTO_COLOR_DURATION", "180"))  # seconds

# ── Limits ────────────────────────────────────────────────────────────────────
MAX_DURATION_SECONDS = int(os.getenv("MAX_DURATION_SECONDS", "1800"))   # 30 minutes
QUEUE_LIMIT          = int(os.getenv("QUEUE_LIMIT", "20"))
COOLDOWN             = int(os.getenv("COOLDOWN", "10"))                 # seconds between /play per chat

# ── Playlist limits ───────────────────────────────────────────────────────────
PLAYLIST_LIMIT       = 10     # playlists per user
PLAYLIST_SONG_LIMIT  = 50     # songs per playlist
