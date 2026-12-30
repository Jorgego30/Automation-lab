# 💾 Backup
- A Bash script that keeps encrypted copies of my config files and essential documents, so I can recover them if a laptop breaks or gets lost.

> 🚧 Status: in development. Features marked as *planned* don't work yet.

## Main features:
* **Encrypted backups** (*planned*): Files are encrypted with restic and can't be read without the password.
* **Laptop to laptop** (*planned*): Each laptop stores its backups on the other one over SSH.
* **Automatic runs** (*planned*): One backup per day, with retries if the other laptop is off.
* **Cleanup** (*planned*): Old backups are deleted, keeping daily, weekly and monthly copies.
* **Alerts** (*planned*): Telegram message when a backup fails or none has been made for days.

## Requirements:
* **restic 0.17.1 or newer**
* **ShellCheck** and **Bats** (only for development)
## Stack:
* **Bash**
* **restic**: chosen over rsync because it encrypts the backups and keeps several versions of each file.
* **ShellCheck** and **Bats** for checking and testing the script
* **Linux**