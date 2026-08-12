# Telegram -> Bale Forwarder

Architecture:
Telegram channel(s) -> Telethon user client -> Bale Bot API -> Bale channel(s)

This version intentionally does NOT use bale-sdk for source reading or destination sending.
Telegram is read with Telethon and Bale is sent through the HTTP Bot API (`tapi.bale.ai/bot<TOKEN>/...`).

## Railway variables

Required:
- `BALE_BOT_TOKEN`
- `TELEGRAM_API_ID`
- `TELEGRAM_API_HASH`

Recommended:
- `TELEGRAM_SESSION` (generate with `python make_session.py` locally)
- `ADMIN_BALE_USER_ID`
- `DATA_DIR=/data`

## First setup

1. Create a Bale bot with @BotFather and put its token in `BALE_BOT_TOKEN`.
2. Add the Bale bot as admin of every destination channel, with permission to post.
3. Get Telegram `API_ID` and `API_HASH` from my.telegram.org.
4. Generate a Telethon StringSession locally:
   `python make_session.py`
5. Put the resulting session into `TELEGRAM_SESSION`.
6. Deploy to Railway.
7. Send `/start` to the Bale control bot.
8. Add a Telegram source using `/addsource @channelusername`.
9. Add a Bale destination using `/adddest <chat_id>`.
10. Test with `/testdest` and start with `/startforward`.

## Commands

/start - menu
/addsource <username/link> - add Telegram source
/sources - list sources
/delsource <id> - delete source
/adddest <chat_id> - add Bale destination
/dests - list destinations
/deldest <id> - delete destination
/testdest - send a test to all Bale destinations
/startforward - start forwarding
/stopforward - stop forwarding
/status - status

The app forwards text and common media (photo, video, document, audio, voice, animation, sticker) by downloading from Telegram and uploading to Bale.
