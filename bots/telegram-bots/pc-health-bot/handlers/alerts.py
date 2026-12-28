# Add principal libraries
import psutil
from logger import logger
from config import ALLOWED_ID, CPU_THRESHOLD, RAM_THRESHOLD, DISK_THRESHOLD, DISK_PATH
from telegram.ext import ContextTypes

# Points below the threshold needed to resolve an alert
RECOVERY_MARGIN = 5

# Alert flags configuration
ALERT_STATE = {
    'cpu' : {'active':False, 'consecutive_hits': 0},
    'ram' : {'active':False},
    'disk' : {'active': False}
}

# Alert function creation
async def check_thresholds(context: ContextTypes.DEFAULT_TYPE):
    try:    
        # Psutil variables
        # Cpu use in percentage
        cpu_use = psutil.cpu_percent(interval=None)
        # Ram use in percentage
        ram_use = psutil.virtual_memory().percent
        # Disk use in percentage 
        try:
            disk_use = psutil.disk_usage(DISK_PATH).percent
        except OSError as e:
            logger.error(f"Error reading disk {DISK_PATH}: {e}")
            disk_use = None

        # CPU alert configuration
        if cpu_use >= CPU_THRESHOLD:
            ALERT_STATE['cpu']['consecutive_hits'] += 1
            if ALERT_STATE['cpu']['consecutive_hits'] >= 3 and not ALERT_STATE['cpu']['active']:
                cpu_alert = f"HIGH CPU USAGE: {cpu_use}%\nCheck your processes with /top_processes and kill the most expensive"
                await context.bot.send_message(chat_id=ALLOWED_ID, text=cpu_alert)
                ALERT_STATE['cpu']['active'] = True
                logger.warning(f"Send alert: High CPU used {cpu_use}%")
        else:
            ALERT_STATE['cpu']['consecutive_hits'] = 0
            if ALERT_STATE['cpu']['active'] and cpu_use < CPU_THRESHOLD - RECOVERY_MARGIN:
                cpu_alert = f"RESOLVED: CPU usage back to normal {cpu_use}%"
                await context.bot.send_message(chat_id=ALLOWED_ID, text=cpu_alert)
                ALERT_STATE['cpu']['active'] = False
                logger.info(f"Solve alert: CPU use {cpu_use}%")

        # RAM alert configuration 
        if ram_use >= RAM_THRESHOLD:
            if not ALERT_STATE['ram']['active']:
                ram_alert = f"HIGH RAM USAGE: {ram_use}%\nCheck your processes and kill the most expensive"
                await context.bot.send_message(chat_id=ALLOWED_ID, text=ram_alert, parse_mode="Markdown")
                ALERT_STATE['ram']['active'] = True
                logger.warning(f"Send alert: High RAM use {ram_use}%")
        elif ALERT_STATE['ram']['active'] and ram_use < RAM_THRESHOLD - RECOVERY_MARGIN:
            ram_alert = f"RESOLVED: RAM usage back to normal {ram_use}%"
            await context.bot.send_message(chat_id=ALLOWED_ID, text=ram_alert, parse_mode="Markdown")
            ALERT_STATE['ram']['active'] = False
            logger.info(f"Solve alert: RAM use {ram_use}%")

        # Skip the disk alert if it couldn't be read
        if disk_use is None:
            return

        # Disk alert configuration 
        if disk_use >= DISK_THRESHOLD:
            if not ALERT_STATE['disk']['active']:
                disk_alert = f"LOW DISK SPACE: {disk_use}%\nCheck your disk usage and try to liberate some space"
                await context.bot.send_message(chat_id=ALLOWED_ID, text=disk_alert, parse_mode="Markdown")
                ALERT_STATE['disk']['active'] = True
                logger.warning(f"Send alert: Low free disk space {disk_use}%")
        elif ALERT_STATE['disk']['active'] and disk_use < DISK_THRESHOLD - RECOVERY_MARGIN:
            disk_alert= f"RESOLVED: Disk usage back to normal {disk_use}%"
            await context.bot.send_message(chat_id=ALLOWED_ID, text=disk_alert, parse_mode="Markdown")
            ALERT_STATE['disk']['active'] = False
            logger.info(f"Solve alert: Disk space {disk_use}%")

    # Send log of errors
    except Exception as e:
        logger.error(f"Error during system threshold check: {e}")