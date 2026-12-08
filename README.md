# 🎵 BABYMUSIC
<div align="center">

![Uploading IMG_20261128_024907.jpg…]()
<img width="1080" height="2400" alt="Screenshot_2026-12-01-17-03-16-27_1c337646f29875672b5a61192b9010f9" src="https://github.com/user-attachments/assets/75c38d62-3525-47da-b805-de413c05494c" />
<img width="1080" height="2400" alt="Screenshot_2026-12-01-17-25-00-48_1c337646f29875672b5a61192b9010f9" src="https://github.com/user-attachments/assets/f3633104-85e3-4fa9-a983-838033a6c664" />


**Advanced Telegram VC Music Bot with Automatic Color-Changing Buttons.**
Fast • Smooth • Powerful — runs on Render, Koyeb, Railway, Heroku, Voroa & any VPS.

Powered by [Pyrogram](https://github.com/pyrogram/pyrogram) & [Py-TgCalls](https://github.com/pytgcalls/pytgcalls)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Pyrogram](https://img.shields.io/badge/Pyrogram-2.x-00BFFF?style=flat-square)
![PyTgCalls](https://img.shields.io/badge/Py--TgCalls-VC-6A5ACD?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

</div>

---

## ✨ Features

- 🎵 High quality VC audio & video streaming
- 🎨 Automatic 4-color changing buttons across all menus & player controls
- 🔁 Queue system with AutoPlay
- ⏯ Pause, resume, skip, stop & seek controls
- 🎚 Speed and bass boost effects
- 📂 Personal playlists
- 📡 Channel play
- 🌐 Multi-language (English, Hindi, Punjabi)
- 🔒 Admin-only controls, owner block lists & broadcast

---

## 🖥️ VPS Setup (Ubuntu 20.04+ / Debian 11+)

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3 python3-pip git ffmpeg screen

cd BABYMUSIC
pip3 install -r requirements.txt

nano .env                      # fill in the variables below
screen -S babymusic            # keep it running after closing terminal
python3 -m BABYMUSIC           # detach: Ctrl+A then D
```

---

## 🔑 Environment Variables

### Required

```env
API_ID=             # my.telegram.org
API_HASH=           # my.telegram.org
BOT_TOKEN=          # @BotFather
OWNER_ID=           # your Telegram user ID
STRING_SESSION=     # Pyrogram session of the assistant account
MONGO_DB_URL=       # MongoDB connection string
```

### Optional

```env
LOGGER_ID=          # log group/channel ID
OWNER_USERNAME=     # default: MGB_NOT_FREE_1
BOT_NAME=           # default: BABY MUSIC
BOT_LINK=           # your bot's t.me link
SUPPORT_GROUP=      # default: https://t.me/DEVIL_HOUSE_WELLCOM
UPDATES_CHANNEL=    # default: https://t.me/RIYA_MUSIC_BOT_786
PING_IMG_URL=       # image shown in /ping
SESSION_NAME=       # default: BABYMUSIC
AUTO_COLOR_BUTTONS= # default: True
AUTO_COLOR_INTERVAL=# default: 12 (seconds)
AUTO_COLOR_DURATION=# default: 180 (seconds)
API_URL=            # optional download API base url
API_KEY=            # optional download API key
USE_COOKIES=        # True: cookies first, API fallback | False: API first
COOKIES_URL=        # batbin.me cookie links, space separated
PORT=               # default: 10000
```

---

## 💬 Community & Support

<p align="center">
  <a href="https://t.me/DEVIL_HOUSE_WELLCOM">
    <img src="https://img.shields.io/badge/Support_Group-Telegram-0088cc?style=for-the-badge&logo=telegram&logoColor=white" />
  </a>
  <a href="https://t.me/RIYA_MUSIC_BOT_786">
    <img src="https://img.shields.io/badge/Updates_Channel-Telegram-6A5ACD?style=for-the-badge&logo=telegram&logoColor=white" />
  </a>
  <a href="https://t.me/MGB_NOT_FREE_1">
    <img src="https://img.shields.io/badge/Contact_Owner-Telegram-4CAF50?style=for-the-badge&logo=telegram&logoColor=white" />
  </a>
</p>

---

## 📜 License

Licensed under the [MIT License](LICENSE) © 2026 **@MGB_NOT_FREE_1 — BABYMUSIC™**
