from netmiko import ConnectHandler
import csv
from core.deploy import validate_vlan_plan
from core import connect


class Vlan_category():
    def __init__(self,name,ip,username,password,device_type):
        self.name = name
        self.ip = ip
        self.username = username
        self.password = password
        self.device_type = device_type
#连接交换机
    def vlan_method(self):
        vlan_list = ConnectHandler(
            device_type=self.device_type,
            host=self.ip,
            username=self.username,
            password=self.password,
        )
        print(f"交换机名称:{self.name},ip地址:{self.ip}-----vlan交换机连接成功")
        return vlan_list.send_command("display vlan")
    def vlan_contrast(self, vlan_plan_param):
            device_vlan_plan = []
            for vlan_row in vlan_plan_param:
                if vlan_row["device_name"] == self.name:
                    device_vlan_plan.append(vlan_row)
                    print(f"下发配置表：{vlan_row['device_name']}：设备配置表{self.name}-一致")
                else:
                    device_vlan_plan.append(vlan_row)
                    print(f"下发配置表：{vlan_row['device_name']}：设备配置表{self.name}不一致")
            return device_vlan_plan

