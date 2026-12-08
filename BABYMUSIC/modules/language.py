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

from pyrogram import filters
from pyrogram.enums import ChatType
from pyrogram.types import CallbackQuery, Message

from BABYMUSIC import bot
from BABYMUSIC.modules.block import group_allowed, user_allowed
from BABYMUSIC.strings import languages_present
from BABYMUSIC.utils.buttons import language_kb, start_auto_color, stop_auto_color
from BABYMUSIC.utils.db import get_chat_lang, set_chat_lang
from BABYMUSIC.utils.language import chat_strings
from BABYMUSIC.utils.permissions import is_user_authorized
from nextgram import rich_edit, rich_heading, rich_note, rich_send


def _menu(chat_id: int, is_private: bool, lang: dict, current: str):
    """Rich message (text + buttons) for the language picker in the given language."""
    text = rich_heading(lang["lang_title"], level=3) + rich_note(lang["lang_1"])
    kb = language_kb(languages_present, current, lang=lang, show_home=is_private)
    return text + kb


# ── /language  (groups AND the bot's PM) ───────────────────────────────────────

@bot.on_message(
    filters.command(["language", "setlang", "lang"])
    & group_allowed
    & user_allowed
)
async def language_cmd(_, message: Message) -> None:
    chat_id = message.chat.id
    is_private = message.chat.type == ChatType.PRIVATE
    render = lambda: _menu(chat_id, is_private, chat_strings(chat_id), get_chat_lang(chat_id))
    sent = await rich_send(bot, chat_id, render())
    start_auto_color(sent, render)


# ── 🌐 Language button on the /start panel (PM) ───────────────────────────────

@bot.on_callback_query(filters.regex(r"^show_lang$"))
async def show_lang_cb(_, cbq: CallbackQuery) -> None:
    await cbq.answer()
    chat_id = cbq.message.chat.id
    is_private = cbq.message.chat.type == ChatType.PRIVATE
    stop_auto_color(chat_id, cbq.message.id)

    render = lambda: _menu(chat_id, is_private, chat_strings(chat_id), get_chat_lang(chat_id))

    try:
        await cbq.message.delete()
    except Exception:
        pass
    sent = await rich_send(bot, chat_id, render())
    start_auto_color(sent, render)


# ── language picked ───────────────────────────────────────────────────────────

@bot.on_callback_query(filters.regex(r"^setlang:(.+)$"))
async def language_cb(_, cbq: CallbackQuery) -> None:
    chat_id = cbq.message.chat.id
    is_private = cbq.message.chat.type == ChatType.PRIVATE
    lang = chat_strings(chat_id)

    if not is_private and not await is_user_authorized(cbq):
        await cbq.answer(lang["lang_5"], show_alert=True)
        return

    code = cbq.data.split(":", 1)[1]

    if code not in languages_present:
        await cbq.answer(lang["lang_3"], show_alert=True)
        return

    if code == get_chat_lang(chat_id):
        await cbq.answer(lang["lang_4"], show_alert=True)
        return

    set_chat_lang(chat_id, code)

    if not is_private and cbq.from_user:
        try:
            set_chat_lang(cbq.from_user.id, code)
        except Exception:
            pass

    new_lang = chat_strings(chat_id)
    await cbq.answer(new_lang["lang_2"], show_alert=True)

    stop_auto_color(chat_id, cbq.message.id)
    render = lambda: _menu(chat_id, is_private, chat_strings(chat_id), get_chat_lang(chat_id))
    try:
        edited = await rich_edit(cbq.message, render())
        start_auto_color(edited or cbq.message, render)
    except Exception:
        pass
