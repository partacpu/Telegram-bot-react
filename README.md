# Telegram Auto-React Bot

Reacts to every message in a group with a random emoji, using Telegram's
native message-reaction feature (the little emoji that pops up under a
message — not a text reply).

## Setup

1. **Create the bot**: message [@BotFather](https://t.me/BotFather) on
   Telegram, run `/newbot`, and copy the token it gives you.

2. **Disable group privacy** (important): in BotFather run
   `/setprivacy` → select your bot → **Disable**.
   Without this, the bot only sees `/commands` and messages that reply to
   or mention it — not regular chat messages.

3. **Add the bot to your group** and make it an **admin** (needed so it
   can react to messages from other members, not just ones sent to it).

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set your token** (either works):
   ```bash
   export TELEGRAM_BOT_TOKEN="123456:ABC-your-token-here"
   ```
   or open `bot.py` and paste it directly into the `TOKEN` variable.

6. **Run it**:
   ```bash
   python bot.py
   ```
   Leave it running (on a server, VPS, Raspberry Pi, etc.) for the bot to
   keep reacting continuously.

## Customizing

Open `bot.py` and edit the config block near the top:

- `REACTION_EMOJIS` — the pool of emojis it picks from randomly. Stick to
  common ones (👍 ❤️ 🔥 🎉 😁 🤔 👏 😂 💯 🙌); Telegram only allows a
  specific set of reaction emojis, and it silently fails on unsupported ones.
- `REACT_PROBABILITY` — `1.0` reacts to every message, `0.3` reacts to
  roughly 30% of them (useful so it doesn't feel spammy in a busy group).
- To react only on specific conditions (e.g. only to photos, only when a
  keyword appears, only when someone replies to the bot), add an `if`
  check inside `handle_message()` before the `set_message_reaction` call.

## Deploying on Railway

This bot uses polling, so it just needs to run as a persistent worker — no
public URL or port required.

1. Push this folder to a GitHub repo.
2. In [Railway](https://railway.app): **New Project → Deploy from GitHub repo**,
   select the repo.
3. Go to the service's **Variables** tab and add:
   - `TELEGRAM_BOT_TOKEN` = your bot token
4. Railway will detect Python via Nixpacks, install `requirements.txt`,
   and use the start command in `railway.json` (`python bot.py`) — the
   included `Procfile` works too as a fallback.
5. Deploy. Check the **Deploy Logs** tab — you should see
   `Bot starting... press Ctrl+C to stop.`

Since it's a long-running worker rather than a web service, you can ignore
Railway's default "expose a port" prompts — this bot doesn't listen on one.

## Notes

- This uses **polling**, which is the simplest way to run it — no public
  URL or webhook server needed. Fine for personal/group bots.
- If reactions stop working, double check the bot is still an admin and
  that group privacy is disabled.
