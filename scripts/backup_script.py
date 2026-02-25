"""
Backup entire ATICE project directory into backup_atice/
"""

import shutil
from pathlib import Path


def backup():
    src = Path(".")
    dst = Path("backup_atice")

    if dst.exists():
        shutil.rmtree(dst)

    shutil.copytree(src, dst, dirs_exist_ok=True)
    print("[✓] Backup created at:", dst)


if __name__ == "__main__":
    backup()
