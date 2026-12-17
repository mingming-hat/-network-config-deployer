import datetime
from pathlib import Path

from core import connect
from datetime import datetime
class H3cbackup():
    def __init__(self):
        self.success_count = 0
        self.fail_count = 0


    def backup_method(self,device_name,device_ip,backup_param):
        count = 0
        count1 = 0
        backup_dir = Path("backups")
        backup_dir.mkdir(parents=True,exist_ok=True)
        now = datetime.now().strftime('%Y%m%d%H%M%S')
        backup_file = backup_dir / f"{device_name}-{now}.txt"
        try:
            with backup_file.open('w',encoding="utf-8") as f:
                f.write(backup_param)
                self.success_count += 1
                print(f"交换机名称：{device_name}-{device_ip}-{count}-备份已保存")
            return {"success": True,
                    f"成功次数":f"{self.success_count}台",
                    f"失败次数":f"{self.fail_count}台",
                    "message": f"备份成功：{backup_file}"}
        except Exception as e:
            self.fail_count += 1
            print(f"交换机名称：{device_name}-{device_ip}--备份失败")
            return {"success": False,
                    "成功次数":f"{self.success_count}台",
                    "失败次数":f"{self.fail_count}台",
                    "message": f"备份失败：{e}",}




