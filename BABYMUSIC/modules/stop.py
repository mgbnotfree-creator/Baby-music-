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
from pyrogram.types import Message

from BABYMUSIC import bot
from BABYMUSIC.core.channels import target_chat
from BABYMUSIC.core.call import leave_vc
from BABYMUSIC.core.queue import clear_queue, queue_size
from BABYMUSIC.modules.block import group_allowed, user_allowed
from BABYMUSIC.utils.language import chat_strings
from BABYMUSIC.utils.permissions import is_user_authorized
from nextgram import rich_heading, rich_note, rich_send


# ── /stop & /end ──────────────────────────────────────────────────────────────

@bot.on_message(
    filters.group
    & filters.command(["stop", "end", "cstop", "cend"])
    & group_allowed
    & user_allowed
)
async def stop_cmd(_, message: Message) -> None:

    chat_id = await target_chat(message)
    if chat_id is None:
        return
    lang = chat_strings(chat_id)

    if not await is_user_authorized(message):
        await rich_send(bot, chat_id, rich_heading(lang["admin_only_title"], level=3))
        return

    await leave_vc(chat_id)

    await rich_send(
        bot, chat_id,
        rich_heading(lang["stop_stopped_title"], level=3)
        + rich_note(lang["stop_stopped_note"]),
    )


# ── /clear ─────────────────────────────────────────────────────────────────────

@bot.on_message(
    filters.group
    & filters.command(["clear", "cclear"])
    & group_allowed
    & user_allowed
)
async def clear_cmd(_, message: Message) -> None:

    chat_id = await target_chat(message)
    if chat_id is None:
        return
    lang = chat_strings(chat_id)

    if not await is_user_authorized(message):
        await rich_send(bot, chat_id, rich_heading(lang["admin_only_title"], level=3))
        return

    try:
        from BABYMUSIC.core.autoplay import reset_autoplay_state
        reset_autoplay_state(chat_id)
    except Exception:
        pass

    if not queue_size(chat_id):
        await rich_send(bot, chat_id, rich_heading(lang["queue_empty_title"], level=3))
        return

    clear_queue(chat_id)
    await rich_send(
        bot, chat_id,
        rich_heading(lang["clear_cleared_title"], level=3)
        + rich_note(lang["clear_cleared_note"]),
    )


# ── /reboot ────────────────────────────────────────────────────────────────────

@bot.on_message(
    filters.command("reboot")
    & group_allowed
    & user_allowed
)
async def reboot_cmd(_, message: Message) -> None:
    chat_id = message.chat.id
    lang = chat_strings(chat_id)
    await leave_vc(chat_id)
    await rich_send(
        bot, chat_id,
        rich_heading(lang["reboot_title"], level=3)
        + rich_note(lang["reboot_note"]),
    )

