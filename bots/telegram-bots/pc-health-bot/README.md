# 🖥️ Pc Health Bot 
- A telegram bot designed to check your pc metrics and alerts you when usage is too high.

## Main features:
* **Strict identity validation:** Security system that filters ID requests for chat  (`TELEGRAM_CHAT_ID`).
* **Hardware metrics in real time:** CPU, RAM and disk storage reports in percentages.
* **Alerts:** Messages alerts when CPU, RAM use and disk storage is too high.

## Requirements:
* **python-telegram-bot[job-queue]==22.8**
* **python-dotenv==1.2.3**
* **psutil==7.2.2**

## Available commands:
* `/start`: Verifies authentication and welcomes the user.
* `/status`: Returns the percentage of use of CPU, RAM and space usage in main disk.
* `/uptime`: Returns time computer has been turned on.
* `/network`: Returns your public IP and net traffic.
* `/top_processes`: Returns the 5 processes using the most CPU.

## Alerts:
- **Threshold**: 90% in RAM, CPU and disk space by default (see Configuration).
- Usage is checked every 10 seconds by default (`CHECK_INTERVAL`).
- CPU must be over the threshold 3 checks in a row to alert.
- `RESOLVED` message when the reading drops more than 5 points below the threshold (under 85% by default).

## Setup
### 1. Create the bot and get your chat ID
1. In Telegram, open @BotFather, send /newbot and follow the steps. Copy the token it gives you.
2. Open @userinfobot and send any message. Copy your ID.
3. Copy the example config and fill in both values. Never commit your .env:
   ```bash
   cp .env.example .env
   ```

4. Once the bot is running, open its chat and send /start. Telegram bots can't message you first.

### 2. Configuration (.env)
| Variable | Required | Default | Description |
|---|---|---|---|
| `TELEGRAM_TOKEN` | Yes | – | Bot token from @BotFather. The bot exits if it's missing. |
| `TELEGRAM_CHAT_ID` | Yes | – | The only chat the bot answers. |
| `CPU_THRESHOLD` | No | `90` | CPU alert threshold, in %. |
| `RAM_THRESHOLD` | No | `90` | RAM alert threshold, in %. |
| `DISK_THRESHOLD` | No | `90` | Disk alert threshold, in %. |
| `CHECK_INTERVAL` | No | `10` | Seconds between alert checks. |

If a number is not valid, the default is used and a warning is logged.

### 3a. Run with Docker (recommended)

```bash
docker compose up -d --build
docker compose logs -f
```

The docker-compose.yml uses:

- `pid: host`: so `/top_processes` sees the PC's processes, not only the container's.
- `network_mode: host`: so `/network` reads the PC's network interfaces.
- `/:/host:ro` with `DISK_PATH=/host`: so disk usage is the PC's real disk (read-only).
- `TZ=Europe/Madrid`: times in logs and `/uptime`. Change it to your time zone.

The container restarts on its own (`restart: unless-stopped`) and runs as a non-root user.

### 3b. Run locally
```bash
python3 -m venv .venv
source .venv/bin/activate        # fish: source .venv/bin/activate.fish
pip install -r requirements.txt
python main.py
```

## Logs
- Shown in the console and saved in bot.log.
- bot.log rotates at 5 MB and keeps 3 old files (bot.log.1 to bot.log.3).
- With Docker, use docker compose logs -f. bot.log stays inside the container, in /app.

## Troubleshooting
- "TELEGRAM_TOKEN isn't defined or is invalid" and the bot exits: check TELEGRAM_TOKEN in .env.
- The bot doesn't answer: check TELEGRAM_CHAT_ID. Denied users appear in the log as Denied access to ...
- Conflict error: the bot is already running somewhere else (for example locally and in Docker). Stop one of them.
- `/network` shows "Unavailable": the bot couldn't reach api.ipify.org (3 s timeout).

## Stack:
* **Python 3.12**
* **Linux**
* **Docker**