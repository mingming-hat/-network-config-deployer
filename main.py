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
        filereader = csv.DictReader(f)
        msg_wechat = []
        for i in filereader:
#定义对象并把值赋值给对象
            h3c_object = H3Cdevice(**i)
            backup_argument = h3c_object.connect_method()

#调用connect.py
            # h3c_object.connect_method()
    #企业微信传参，并返回结果给result
            result = backup_object.backup_method(h3c_object.name, h3c_object.ip, backup_argument)
            msg_wechat.append({
                "name": h3c_object.name,
                "ip": h3c_object.ip,
                "result": result,
            })
#调用msg_wechat列表
wechat_push(msg_wechat)


