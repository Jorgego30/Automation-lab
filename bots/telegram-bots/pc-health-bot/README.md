# 🖥️ Pc Health Bot: 
- A telegram bot designed to check your pc metrics and alerts you when usage is too high.

## Main features:
* **Strict identity validation:** Security system that filters ID requests for chat  (`ALLOWED_ID`).
* **Hardware metrics in real time:** CPU, RAM and disk storage reports in percentages.
* **Alerts:** Messages alerts when CPU, RAM use and disk storage is too high.

## Requirements:
* **python-telegram-bot >= 22.8**
* **python-dotenv >= 1.2.2**
* **psutil >= 7.2.2**
* **APScheduler >= 3.11.3**

## Available commands:
* `/start`: Verifies authentication and welcomes the user.
* `/status`: Returns the percentage of use of CPU, RAM and space usage in main disk.
* `/uptime`: Returns time computer has been turned on.
* `/network`: Returns your public IP and net traffic.
* `/top_processes`: Returns most expensive processes.

## Alerts:
- **Threshold**: 90% in RAM, CPU, DISK space.
- Usage is checked every 10 seconds.
- CPU must be over the threshold 3 checks in a row to alert.
- ```RESOLVED``` message when the reading drops below the threshold.

## Stack:
* **Python 3**
* **Linux**
* **Docker**