import datetime
from pathlib import Path

from core import connect
from datetime import datetime
class H3cbackup():
    def backup_method(self,device_name,backup_param):
        print(f"{backup_param}")
        backup_dir = Path("backups")
        backup_dir.mkdir(parents=True,exist_ok=True)
        now = datetime.now().strftime('%Y%m%d%H%M%S')
        backup_file = backup_dir / f"{device_name}-{now}.txt"
        with backup_file.open('w',encoding="utf-8") as f:
            f.write(backup_param)
        print(f"备份已保存：{backup_param}")





