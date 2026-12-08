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

import asyncio
import time
from typing import Callable, Optional

from pyrogram.errors import FloodWait
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

import config
from BABYMUSIC.utils.db import is_thumbnail_enabled
from BABYMUSIC.utils.formatters import progress_bar
from nextgram import rich_edit, rich_esc

# ── Automatic 4-Color Cycler (Blue, Green, Red, Default/Dark) ────────────────
BUTTON_STYLES = ("primary", "success", "danger", None)
_phase: int = 0
_btn_seq: int = 0

# Background live color-change tasks per message: (chat_id, msg_id) -> Task
_color_tasks: dict[tuple[int, int], asyncio.Task] = {}
_chat_task_keys: dict[int, list[tuple[int, int]]] = {}
_MAX_TASKS_PER_CHAT = 3


def advance_color_cycle() -> None:
    """Shift global color phase so every button changes color on the next redraw."""
    global _phase, _btn_seq
    _phase = (_phase + 1) % len(BUTTON_STYLES)
    _btn_seq = _phase


def auto_style() -> Optional[str]:
    """Return the next automatic rotating color style for every button."""
    global _btn_seq
    style = BUTTON_STYLES[_btn_seq % len(BUTTON_STYLES)]
    _btn_seq += 1
    return style


# Backward-compatible alias
def random_style() -> Optional[str]:
    return auto_style()


def stop_auto_color(chat_id: int, message_id: int) -> None:
    """Cancel live automatic color cycling on a specific message."""
    key = (chat_id, message_id)
    task = _color_tasks.pop(key, None)
    if task and not task.done():
        task.cancel()
    keys = _chat_task_keys.get(chat_id)
    if keys and key in keys:
        keys.remove(key)


def start_auto_color(
    msg,
    render_fn: Callable[[], str],
    interval: Optional[int] = None,
    duration: Optional[int] = None,
) -> None:
    """
    Automatically change button colors on ANY rich message in the background.
    FloodWait-safe and automatically cleans up when edited, deleted, or expired.
    """
    if not getattr(config, "AUTO_COLOR_BUTTONS", True) or msg is None:
        return
    chat = getattr(msg, "chat", None)
    msg_id = getattr(msg, "id", None)
    if not chat or not msg_id:
        return

    chat_id = chat.id
    key = (chat_id, msg_id)
    stop_auto_color(chat_id, msg_id)

    # Cap concurrent animated messages per chat to avoid Telegram FloodWaits
    keys = _chat_task_keys.setdefault(chat_id, [])
    while len(keys) >= _MAX_TASKS_PER_CHAT:
        old_key = keys.pop(0)
        old_task = _color_tasks.pop(old_key, None)
        if old_task and not old_task.done():
            old_task.cancel()
    keys.append(key)

    step_interval = max(
        5,
        int(interval if interval is not None else getattr(config, "AUTO_COLOR_INTERVAL", 12)),
    )
    max_duration = max(
        step_interval,
        int(duration if duration is not None else getattr(config, "AUTO_COLOR_DURATION", 180)),
    )

    async def _runner() -> None:
        deadline = time.time() + max_duration
        try:
            while time.time() < deadline:
                await asyncio.sleep(step_interval)
                advance_color_cycle()
                try:
                    await rich_edit(msg, render_fn())
                except FloodWait as fw:
                    await asyncio.sleep(min(int(getattr(fw, "value", 5)) + 2, 60))
                except Exception as e:
                    if "MESSAGE_NOT_MODIFIED" in str(e):
                        continue
                    break
        except asyncio.CancelledError:
            pass
        finally:
            if _color_tasks.get(key) is asyncio.current_task():
                _color_tasks.pop(key, None)
            c_keys = _chat_task_keys.get(chat_id)
            if c_keys and key in c_keys:
                c_keys.remove(key)

    try:
        loop = asyncio.get_running_loop()
        _color_tasks[key] = loop.create_task(_runner())
    except RuntimeError:
        pass


def _t(lang: Optional[dict], key: str, default: str) -> str:
    return (lang or {}).get(key, default)


def _tg_btn(
    text: str,
    callback_data: str,
    style: Optional[str] = "AUTO",
    emoji_id: Optional[str] = None,
) -> str:
    resolved_style = auto_style() if style == "AUTO" else style
    style_attr = f' style="{resolved_style}"' if resolved_style else ""
    icon_attr = f' icon_custom_emoji_id="{emoji_id}"' if emoji_id else ""
    return (
        f'<tg-button type="callback_data"{style_attr}{icon_attr} '
        f'data="{callback_data}">{text}</tg-button>'
    )


def _url_btn(
    text: str,
    url: str,
    style: Optional[str] = "AUTO",
    emoji_id: Optional[str] = None,
) -> str:
    """Rich-message URL button with automatic cycling color & optional custom emoji."""
    resolved_style = auto_style() if style == "AUTO" else style
    style_attr = f' style="{resolved_style}"' if resolved_style else ""
    icon_attr = f' icon_custom_emoji_id="{emoji_id}"' if emoji_id else ""
    return (
        f'<tg-button type="url"{style_attr}{icon_attr} '
        f'url="{url}">{text}</tg-button>'
    )


def _lbl(lang: Optional[dict], key: str, default: str) -> str:
    """Localized label, HTML-escaped (labels contain '&')."""
    return rich_esc(_t(lang, key, default))


def _row(*buttons: str) -> str:
    """One full-width row of buttons."""
    return "<tg-button-row>" + "".join(buttons) + "</tg-button-row>"


def _owner_url() -> str:
    uname = getattr(config, "OWNER_USERNAME", "MGB_NOT_FREE_1").lstrip("@")
    if uname:
        return f"https://t.me/{uname}"
    return f"tg://user?id={config.OWNER_ID}"


def _source_url() -> str:
    return getattr(config, "SOURCE_URL", config.UPDATES_CHANNEL)


# ═════════════════════════════════════════════════════════════════════════════
# PLAYER CONTROLS  (now-playing message + /seek result)
# ═════════════════════════════════════════════════════════════════════════════
def player_controls_kb(
    elapsed: float,
    total: float,
    chat_id: Optional[int] = None,
    lang: Optional[dict] = None,
) -> str:
    bar = progress_bar(elapsed, total)
    html = (
        _row(_tg_btn(rich_esc(bar), "noop", auto_style(), "5933749305155260825"))
        + _row(
            _tg_btn("ʀᴇsᴜᴍᴇ", "resume", auto_style(), "5926907555396718571"),
            _tg_btn("ᴘᴀᴜsᴇ", "pause", auto_style(), "5407085262675138025"),
            _tg_btn("sᴋɪᴘ", "skip", auto_style(), "5929509352095354418"),
            _tg_btn("ᴇɴᴅ", "stop", auto_style(), "5927022501606460935"),
        )
    )

    if chat_id is None:
        return html

    thumb_on = is_thumbnail_enabled(chat_id)
    try:
        from BABYMUSIC.core.autoplay import is_autoplay
        autoplay_on = is_autoplay(chat_id)
    except Exception:
        autoplay_on = False

    autoplay_label = (
        _t(lang, "btn_autoplay_on", "ᴀᴜᴛᴏᴘʟᴀʏ | ᴏɴ") if autoplay_on
        else _t(lang, "btn_autoplay_off", "ᴀᴜᴛᴏᴘʟᴀʏ | ᴏғғ")
    )
    thumb_label = (
        _t(lang, "btn_thumb_on", "ᴛʜᴜᴍʙ | ᴏɴ") if thumb_on
        else _t(lang, "btn_thumb_off", "ᴛʜᴜᴍʙ | ᴏғғ")
    )
    close_label = _t(lang, "btn_close", "⌯ ᴄʟᴏsᴇ ⌯")

    html += (
        _row(
            _tg_btn(
                autoplay_label,
                "autoplay_toggle",
                auto_style(),
                "5084979757905347540" if autoplay_on else "5134202243486057363",
            ),
            _tg_btn(
                thumb_label,
                "thumb_toggle",
                auto_style(),
                "5219834485389927168" if thumb_on else "5407085262675138025",
            ),
        )
        + _row(_tg_btn(close_label, "close_player", auto_style(), "5122933683820430249"))
    )
    return html


def support_updates_pills(lang: Optional[dict] = None) -> str:
    """Inline 'Support' / 'Updates' pill buttons with automatic color change."""
    return (
        "<p>"
        + _url_btn(_t(lang, "pill_support", "sᴜᴘᴘᴏʀᴛ"), config.SUPPORT_GROUP, auto_style(), "5933723668495470258")
        + " "
        + _url_btn(_t(lang, "pill_updates", "ᴜᴘᴅᴀᴛᴇs"), config.UPDATES_CHANNEL, auto_style(), "5958472661624426340")
        + "</p>"
    )


# ═════════════════════════════════════════════════════════════════════════════
# QUEUE
# ═════════════════════════════════════════════════════════════════════════════
def skip_clear_kb(lang: Optional[dict] = None) -> str:
    return _row(
        _tg_btn(_lbl(lang, "btn_skip", "⌯ sᴋɪᴘ ⌯"), "skip", auto_style(), "5929509352095354418"),
        _tg_btn(_lbl(lang, "btn_clear", "⌯ ᴄʟᴇᴀʀ ⌯"), "clear", auto_style(), "5927022501606460935"),
    )


# ═════════════════════════════════════════════════════════════════════════════
# SUPPORT / REPO
# ═════════════════════════════════════════════════════════════════════════════
def support_kb(lang: Optional[dict] = None) -> str:
    return _row(
        _url_btn(_lbl(lang, "btn_support", "sᴜᴘᴘᴏʀᴛ"), config.SUPPORT_GROUP, auto_style(), "5933723668495470258"),
        _url_btn(_lbl(lang, "btn_updates", "ᴜᴘᴅᴀᴛᴇs"), config.UPDATES_CHANNEL, auto_style(), "5958472661624426340"),
    )


def repo_kb(source_url: str, lang: Optional[dict] = None) -> str:
    return (
        _row(
            _url_btn(_lbl(lang, "btn_source", "sᴏᴜʀᴄᴇ ᴄᴏᴅᴇ"), source_url, auto_style(), "5926991217064676693"),
            _url_btn(_lbl(lang, "btn_fork", "ғᴏʀᴋ"), source_url, auto_style(), "5219834485389927168"),
        )
        + _row(
            _url_btn(_lbl(lang, "btn_support", "sᴜᴘᴘᴏʀᴛ"), config.SUPPORT_GROUP, auto_style(), "5933723668495470258"),
            _url_btn(_lbl(lang, "btn_updates", "ᴜᴘᴅᴀᴛᴇs"), config.UPDATES_CHANNEL, auto_style(), "5958472661624426340"),
        )
    )


# ═════════════════════════════════════════════════════════════════════════════
# ADMIN INVITE & LOGGER
# ═════════════════════════════════════════════════════════════════════════════
def make_admin_kb(bot_id: int, styled: bool = False, lang: Optional[dict] = None) -> str:
    return _row(
        _url_btn(
            _lbl(lang, "btn_make_admin", "ᴍᴀᴋᴇ ᴍᴇ ᴀᴅᴍɪɴ"),
            f"tg://user?id={bot_id}",
            auto_style(),
            "5116116063188157350",
        ),
    )


def added_by_kb(user_id: int, user_name: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[
        InlineKeyboardButton(f"👤 {user_name}", user_id=user_id),
    ]])


def added_by_rich_kb(user_id: int, user_name: str) -> str:
    return _row(
        _url_btn(
            rich_esc(f"👤 {user_name}"),
            f"tg://user?id={user_id}",
            auto_style(),
            "5116116063188157350",
        ),
    )


# ═════════════════════════════════════════════════════════════════════════════
# /start
# ═════════════════════════════════════════════════════════════════════════════
def start_private_kb(lang: Optional[dict] = None) -> str:
    return (
        _row(_url_btn(_lbl(lang, "btn_add_me", "ᴧᴅᴅ мᴇ ʙᴧʙʏ"), f"{config.BOT_LINK}?startgroup=true", auto_style(), "5926907555396718571"))
        + _row(
            _url_btn(_lbl(lang, "btn_support", "sᴜᴘᴘᴏʀᴛ"), config.SUPPORT_GROUP, auto_style(), "5933723668495470258"),
            _url_btn(_lbl(lang, "btn_updates", "ᴜᴘᴅᴀᴛᴇs"), config.UPDATES_CHANNEL, auto_style(), "5958472661624426340"),
        )
        + _row(_tg_btn(_lbl(lang, "btn_help", "ʜᴇʟᴘ & ᴄᴏᴍᴍᴀɴᴅs"), "show_help", auto_style(), "5219834485389927168"))
        + _row(
            _url_btn(_lbl(lang, "btn_owner", "ᴏᴡɴᴇʀ"), _owner_url(), auto_style(), "5116116063188157350"),
            _url_btn(_lbl(lang, "btn_source_short", "sᴏᴜʀᴄᴇ"), _source_url(), auto_style(), "5926991217064676693"),
        )
        + _row(_tg_btn(_lbl(lang, "btn_language", "ʟᴀɴɢᴜᴀɢᴇ"), "show_lang", auto_style(), "5206587423269593472"))
    )


def start_group_kb(lang: Optional[dict] = None) -> str:
    return (
        _row(
            _url_btn(_lbl(lang, "btn_add_me", "ᴧᴅᴅ мᴇ ʙᴧʙʏ"), f"{config.BOT_LINK}?startgroup=true", auto_style(), "5926907555396718571"),
            _url_btn(_lbl(lang, "btn_support", "sᴜᴘᴘᴏʀᴛ"), config.SUPPORT_GROUP, auto_style(), "5933723668495470258"),
        )
        + _row(_tg_btn(_lbl(lang, "btn_help", "ʜᴇʟᴘ & ᴄᴏᴍᴍᴀɴᴅs"), "show_help", auto_style(), "5219834485389927168"))
    )


# ═════════════════════════════════════════════════════════════════════════════
# HELP MENU
# ═════════════════════════════════════════════════════════════════════════════
def _help_grid(lang: Optional[dict] = None) -> str:
    def b(key: str, default: str, data: str, eid: str) -> str:
        return _tg_btn(_lbl(lang, key, default), data, auto_style(), eid)

    return (
        _row(
            b("help_btn_admin", "ᴧᴅᴍɪɴ", "help_admin", "5116116063188157350"),
            b("help_btn_autoplay", "ᴧ-ᴘʟᴀʏ", "help_autoplay", "5134202243486057363"),
            b("help_btn_gcast", "ɢ-ᴄᴧsᴛ", "help_gcast", "5958472661624426340"),
        )
        + _row(
            b("help_btn_blchat", "ʙʟ-ᴄʜᴧᴛ", "help_blchat", "5927022501606460935"),
            b("help_btn_blusers", "ʙʟ-ᴜsᴇʀs", "help_blusers", "5927022501606460935"),
            b("help_btn_ping", "ᴘɪɴɢ", "help_ping", "5134183530313548836"),
        )
        + _row(
            b("help_btn_play", "ᴘʟᴀʏ", "help_play", "5933749305155260825"),
            b("help_btn_speed", "sᴘᴇᴇᴅ", "help_speed", "5929229483436412274"),
            b("help_btn_info", "ɪɴғᴏ", "help_info", "5926941352494370375"),
        )
        + _row(
            b("help_btn_playlist", "ᴘʟᴀʏʟɪsᴛ", "help_playlist", "5929509352095354418"),
            b("help_btn_channel", "ᴄʜᴀɴɴᴇʟ", "help_channel", "5958472661624426340"),
        )
    )


def help_menu_kb(lang: Optional[dict] = None) -> str:
    return _help_grid(lang) + _row(
        _tg_btn(_lbl(lang, "btn_close", "⌯ ᴄʟᴏsᴇ ⌯"), "close_help", auto_style(), "5122933683820430249"),
    )


def help_menu_home_kb(lang: Optional[dict] = None) -> str:
    return _help_grid(lang) + _row(
        _tg_btn(_lbl(lang, "btn_home", "⌯ ʜᴏᴍᴇ ⌯"), "go_back", auto_style(), "5084979757905347540"),
    )


def help_back_kb(lang: Optional[dict] = None) -> str:
    return (
        _row(_tg_btn(_lbl(lang, "btn_back", "⌯ ʙᴀᴄᴋ ⌯"), "show_help", auto_style(), "5084979757905347540"))
        + _row(_tg_btn(_lbl(lang, "btn_close", "⌯ ᴄʟᴏsᴇ ⌯"), "close_help", auto_style(), "5122933683820430249"))
    )


# ═════════════════════════════════════════════════════════════════════════════
# /language
# ═════════════════════════════════════════════════════════════════════════════
def language_kb(
    languages_present: dict,
    current: str,
    row_width: int = 2,
    lang: Optional[dict] = None,
    show_home: bool = False,
) -> str:
    buttons = [
        _tg_btn(
            rich_esc(f"✓ {name}" if code == current else name),
            f"setlang:{code}",
            auto_style(),
            "5084979757905347540" if code == current else None,
        )
        for code, name in languages_present.items()
    ]
    html = "".join(
        _row(*buttons[i:i + row_width]) for i in range(0, len(buttons), row_width)
    )
    if show_home:
        html += _row(_tg_btn(_lbl(lang, "btn_home", "⌯ ʜᴏᴍᴇ ⌯"), "go_back", auto_style(), "5084979757905347540"))
    html += _row(_tg_btn(_lbl(lang, "btn_close", "⌯ ᴄʟᴏsᴇ ⌯"), "close_help", auto_style(), "5122933683820430249"))
    return html
