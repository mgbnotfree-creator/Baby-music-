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

"""
Utility commands:
  /repo  — send source code link
  /id    — get IDs of message / user / chat / replied message
"""

import config
from pyrogram import filters
from pyrogram.types import Message

from BABYMUSIC import bot
from BABYMUSIC.modules.block import user_allowed
from BABYMUSIC.utils.buttons import repo_kb, start_auto_color
from BABYMUSIC.utils.language import chat_strings
from nextgram import (
    rich_details,
    rich_heading,
    rich_kv_table,
    rich_note,
    rich_reply,
)

# ── Source repo URL ────────────────────────────────────────────────────────────
SOURCE_URL = getattr(config, "SOURCE_URL", "https://t.me/RIYA_MUSIC_BOT_786")


# ── /repo ──────────────────────────────────────────────────────────────────────
@bot.on_message(filters.command("repo") & user_allowed)
async def repo_cmd(_, message: Message) -> None:

    lang = chat_strings(message.chat.id)
    content = (
        rich_heading(lang["repo_title"], level=3)
        + "<p>❍ ᴀᴅᴠᴀɴᴄᴇᴅ ᴍᴜsɪᴄ ʙᴏᴛ, ᴅᴇᴠᴇʟᴏᴘᴇᴅ ʙʏ <b>@MGB_NOT_FREE_1</b> ❤️</p>"
        + rich_details(
            "⚡ ʜᴏsᴛɪɴɢ sᴜᴘᴘᴏʀᴛ",
            rich_kv_table([
                ("ғʀᴇᴇ", "ʀᴇɴᴅᴇʀ ✅ · ᴋᴏʏᴇʙ ✅ · ʀᴀɪʟᴡᴀʏ ✅"),
                ("ᴘʀᴇᴍɪᴜᴍ", "ʜᴇʀᴏᴋᴜ 💎 · ᴠᴘs 🚀 (24x7 sᴍᴏᴏᴛʜ ʜᴏsᴛ)"),
            ]),
            open=True,
        )
        + rich_note(
            f"{lang['repo_note']} <a href='{SOURCE_URL}'>ʙᴀʙʏᴍᴜsɪᴄ</a>"
        )
    )

    render_repo = lambda: content + repo_kb(SOURCE_URL, lang)
    sent = await rich_reply(message, render_repo())
    start_auto_color(sent, render_repo)


# ── /id ────────────────────────────────────────────────────────────────────────

@bot.on_message(filters.command("id") & user_allowed)
async def id_cmd(client, message: Message) -> None:

    chat       = message.chat
    your_id    = message.from_user.id if message.from_user else "N/A"
    message_id = message.id
    reply      = message.reply_to_message

    # ── Base rows ──────────────────────────────────────────────────────────────
    rows = [
        ("<a href='{}'>ᴍᴇssᴀɢᴇ ɪᴅ</a>".format(message.link), f"<code>{message_id}</code>"),
        (f"<a href='tg://user?id={your_id}'>ʏᴏᴜʀ ɪᴅ</a>", f"<code>{your_id}</code>"),
    ]

    # ── Optional: lookup another user by username or ID ───────────────────────
    args = message.command[1:]
    if args:
        try:
            target    = await client.get_users(args[0])
            target_id = target.id
            rows.append((f"<a href='tg://user?id={target_id}'>ᴜsᴇʀ ɪᴅ</a>", f"<code>{target_id}</code>"))
        except Exception:
            await rich_reply(
                message,
                rich_heading("❍ ᴜsᴇʀ ɴᴏᴛ ғᴏᴜɴᴅ", level=3),
            )
            return

    # ── Chat ID ────────────────────────────────────────────────────────────────
    if chat.username:
        chat_link = f"https://t.me/{chat.username}"
    else:
        chat_link = f"tg://user?id={chat.id}"

    rows.append((f"<a href='{chat_link}'>ᴄʜᴀᴛ ɪᴅ</a>", f"<code>{chat.id}</code>"))

    # ── Replied message ────────────────────────────────────────────────────────
    if reply and not getattr(reply, "empty", True):

        # Replied user ID
        if reply.from_user and not getattr(reply, "sender_chat", None):
            rows.append((f"<a href='{reply.link}'>ʀᴇᴘʟɪᴇᴅ ᴍsɢ ɪᴅ</a>", f"<code>{reply.id}</code>"))
            rows.append((
                f"<a href='tg://user?id={reply.from_user.id}'>ʀᴇᴘʟɪᴇᴅ ᴜsᴇʀ</a>",
                f"<code>{reply.from_user.id}</code>",
            ))

        # Forwarded from channel
        fwd_chat = getattr(reply, "forward_from_chat", None)
        if fwd_chat:
            rows.append(("ғᴡᴅ ᴄʜᴀɴɴᴇʟ", fwd_chat.title))
            rows.append(("ғᴡᴅ ᴄʜᴀɴɴᴇʟ ɪᴅ", f"<code>{fwd_chat.id}</code>"))

        # Sender chat (anonymous group admin / channel post)
        sender_chat = getattr(reply, "sender_chat", None)
        if sender_chat:
            rows.append(("sᴇɴᴅᴇʀ ᴄʜᴀᴛ", sender_chat.title))
            rows.append(("sᴇɴᴅᴇʀ ᴄʜᴀᴛ ɪᴅ", f"<code>{sender_chat.id}</code>"))

    content = (
        rich_heading("❍ ɪᴅ ɪɴғᴏ", level=3)
        + rich_kv_table(rows)
    )

    await rich_reply(message, content)

