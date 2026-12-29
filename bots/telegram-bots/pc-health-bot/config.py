# Add principal libraries
import os
from logger import logger
from dotenv import load_dotenv

# Read .env file
load_dotenv()

# Token id
TOKEN = os.getenv("TELEGRAM_TOKEN", "0")

# Chat id
ALLOWED_ID_STR = os.getenv("TELEGRAM_CHAT_ID", "0")

try:
    # Convert ID to an int
    ALLOWED_ID = int(ALLOWED_ID_STR)
except ValueError:
    # Logs for an exception reading the ID
    logger.error("TELEGRAM_CHAT_ID value in .env isn't a correct int")
    ALLOWED_ID = 0

# Check if the TOKEN in the config file is valid
if TOKEN == "0" or not TOKEN:
    logger.error("TELEGRAM_TOKEN isn't defined or is invalid in .env file")
    raise SystemExit(1)
elif ALLOWED_ID == 0:
    logger.warning("TELEGRAM_CHAT_ID isn't defined or is invalid in .env file")
else:
    # Log to register a correct TOKEN in .env
    logger.info("Configuration correctly from .env")

# Read a number from .env, or use the default if it isn't valid
def get_number(name, default, cast=float):
    value = os.getenv(name, default)
    try:
        return cast(value)
    except ValueError:
        logger.warning(f"{name} value in .env isn't valid, using {default}")
        return default

# Alert settings
CPU_THRESHOLD = get_number("CPU_THRESHOLD", 90.0)
RAM_THRESHOLD = get_number("RAM_THRESHOLD", 90.0)
DISK_THRESHOLD = get_number("DISK_THRESHOLD", 90.0)
CHECK_INTERVAL = get_number("CHECK_INTERVAL", 10, int)

# Disk to measure: "/" in local, "/host" in Docker
DISK_PATH = os.getenv("DISK_PATH") or "/"