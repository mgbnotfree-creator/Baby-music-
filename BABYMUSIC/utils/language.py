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

from BABYMUSIC.strings import DEFAULT_LANG, get_string
from BABYMUSIC.utils.db import get_chat_lang
from BABYMUSIC.utils.routes import notify_chat


def chat_strings(chat_id: int) -> dict:
    """This chat's chosen language strings (falls back to English)."""
    try:
        lang = get_chat_lang(notify_chat(chat_id))   # channel VC -> its group's language
    except Exception:
        lang = DEFAULT_LANG
    return get_string(lang)
