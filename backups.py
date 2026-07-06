import shutil
import os
from datetime import datetime


def backup_database():

    os.makedirs("backups", exist_ok=True)

    filename = datetime.now().strftime(
        "backups/sagi_backup_%Y%m%d_%H%M%S.db"
    )

    shutil.copy(
        "database/sagi.db",
        filename
    )

    return filename
