from core import connect
from core.connect import H3Cdevice
from core.backup import H3cbackup
from core.alarm import wechat_push
import os
import csv
#创建对象
backup_object = H3cbackup()
if __name__ == "__main__":

    with open("config/devices.csv",'r',newline="",encoding="utf-8") as f:
        #转换成字典
        filereader = csv.DictReader(f)
        #空列表存推送企业微信字段
        msg_wechat = []
        for i in filereader:
            try:
                #解包交给h3c_object
                    h3c_object = H3Cdevice(**i)
                #调用方法并原路返回结果，有return有返回，没有就不返回
                    backup_argument = h3c_object.connect_method()
#调用connect.py
            # h3c_object.connect_method()
#企业微信传参，并返回结果给result，
                    result = backup_object.backup_method(h3c_object.name, h3c_object.ip, backup_argument)
            except Exception as e:
                    backup_object.fail_count += 1
                    result = {
                        "success": False,
                        "成功次数": f"{backup_object.success_count}台",
                        "失败次数": f"{backup_object.fail_count}台",
                        "message": f"设备处理失败：{e}",
                    }
            # 定义对象并把值赋值给对象,加了异常兜底backup的失败原因，
            msg_wechat.append({"name": h3c_object.name,"ip": h3c_object.ip,"result": result,})



#调用msg_wechat列表
wechat_push(msg_wechat)

