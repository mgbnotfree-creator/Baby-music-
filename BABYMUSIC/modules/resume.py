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

from BABYMUSIC import bot, call_py
from BABYMUSIC.core.channels import target_chat
from BABYMUSIC.modules.block import group_allowed, user_allowed
from BABYMUSIC.utils.language import chat_strings
from BABYMUSIC.utils.permissions import is_user_authorized
from nextgram import rich_esc, rich_heading, rich_note, rich_send


@bot.on_message(
    filters.group
    & filters.command(["resume", "cresume"])
    & group_allowed
    & user_allowed
)
async def resume_cmd(_, message: Message) -> None:

    chat_id = await target_chat(message)
    if chat_id is None:
        return
    lang = chat_strings(chat_id)

    if not await is_user_authorized(message):
        await rich_send(
            bot, chat_id,
            rich_heading(lang["admin_only_title"], level=3)
            + rich_note(lang["admin_only_note"]),
        )
        return

    try:
        await call_py.resume(chat_id)
        await rich_send(
            bot, chat_id,
            rich_heading(lang["resume_title"], level=3)
            + rich_note(lang["resume_note"]),
        )
    except Exception as e:
        await rich_send(
            bot, chat_id,
            rich_heading(lang["resume_failed_title"], level=3)
            + rich_note(f"<code>{rich_esc(e)}</code>"),
        )

