# ═══════════════════════════════════════════════════════════════
#                     🎵 BABYMUSIC
#
#               © 2026 @MGB_NOT_FREE_1
#
#            Owner   : @MGB_NOT_FREE_1
#            Group   : https://t.me/DEVIL_HOUSE_WELLCOM
#            Channel : https://t.me/RIYA_MUSIC_BOT_786
#
#            Copyright © 2026 BABYMUSIC. All rights reserved.
# ═══════════════════════════════════════════════════════════════

import logging
import os
import re

import yaml

import config

logger = logging.getLogger(__name__)

_LANGS_DIR = os.path.join(os.path.dirname(__file__), "langs")

# Matches <emoji id="...">X</emoji> and keeps only the X (plain emoji) inside.
_EMOJI_TAG_RE = re.compile(r'<emoji id="[^"]*">(.*?)</emoji>')


def _strip_premium_emoji(data: dict) -> dict:
    """Drop the <emoji id="..."> wrapper, keeping the plain emoji inside —
    used when config.PREMIUM_EMOJI is False."""
    for key, value in data.items():
        if isinstance(value, str) and "<emoji" in value:
            data[key] = _EMOJI_TAG_RE.sub(r"\1", value)
    return data


_CODE_RE = re.compile(r"^[a-z]{2,3}(-[a-z]{2,3})?$")

languages: dict = {}          # code -> {key: text, ...}
languages_present: dict = {}  # code -> display name (for the /language menu)

DEFAULT_LANG = "en"


def get_string(lang: str) -> dict:
    """Strings for `lang`, or English if it isn't loaded/valid."""
    return languages.get(lang) or languages[DEFAULT_LANG]


def _load_one(code: str, path: str) -> dict | None:
    try:
        with open(path, encoding="utf8") as f:
            data = yaml.safe_load(f) or {}
    except Exception as e:
        logger.warning(f"[strings] {code}.yml is not valid YAML, skipping: {e}")
        return None

    if not isinstance(data, dict) or not data.get("name"):
        logger.warning(
            f"[strings] {code}.yml has no top-level 'name:' key, skipping. "
            "(every language file needs one — see strings/langs/en.yml)"
        )
        return None

    return data


def _load_all() -> None:
    languages.clear()
    languages_present.clear()

    if not os.path.isdir(_LANGS_DIR):
        logger.error(f"[strings] langs directory missing: {_LANGS_DIR}")
        return

    en_path = os.path.join(_LANGS_DIR, f"{DEFAULT_LANG}.yml")
    base = _load_one(DEFAULT_LANG, en_path) if os.path.exists(en_path) else None
    if base is None:
        logger.error("[strings] strings/langs/en.yml is missing or broken — "
                      "the bot needs this file to run.")
        base = {"name": "🇺🇸 English"}
    if not config.PREMIUM_EMOJI:
        base = _strip_premium_emoji(base)
    languages[DEFAULT_LANG] = base
    languages_present[DEFAULT_LANG] = base["name"]

    for filename in sorted(os.listdir(_LANGS_DIR)):
        if not filename.endswith(".yml"):
            continue

        code = filename[:-4]
        if code == DEFAULT_LANG:
            continue

        if not _CODE_RE.match(code):
            logger.warning(
                f"[strings] '{filename}' isn't a valid language code "
                "(expected 2-3 letters, e.g. 'hi.yml' or 'pa.yml'), skipping."
            )
            continue

        data = _load_one(code, os.path.join(_LANGS_DIR, filename))
        if data is None:
            continue

        for key, value in languages[DEFAULT_LANG].items():
            data.setdefault(key, value)

        if not config.PREMIUM_EMOJI:
            data = _strip_premium_emoji(data)

        languages[code] = data
        languages_present[code] = data["name"]


_load_all()
