import datetime
from pathlib import Path

from core import connect
from datetime import datetime
class H3cbackup():
    def backup_method(self,device_name,device_ip,backup_param):
        backup_dir = Path("backups")
        backup_dir.mkdir(parents=True,exist_ok=True)
        now = datetime.now().strftime('%Y%m%d%H%M%S')
        backup_file = backup_dir / f"{device_name}-{now}.txt"
        with backup_file.open('w',encoding="utf-8") as f:
            f.write(backup_param)
            print(f"交换机名称：{device_name}-{device_ip}--备份已保存")





