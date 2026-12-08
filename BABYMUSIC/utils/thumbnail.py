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

from typing import Optional

from nextgram import rich_img


FALLBACK_THUMBNAIL = ""


def get_thumbnail(song: dict) -> Optional[str]:
    thumb = (song or {}).get("thumbnail")

    if isinstance(thumb, str) and thumb.startswith(("http://", "https://")):
        return thumb

    return FALLBACK_THUMBNAIL or None


def thumbnail_html(song: dict, show: bool = True) -> str:
    if not show:
        return ""

    thumb = get_thumbnail(song)
    return rich_img(thumb) if thumb else ""
