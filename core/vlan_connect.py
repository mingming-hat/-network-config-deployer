from netmiko import ConnectHandler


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
        # return vlan_list.send_command("display vlan")
        #把返回值赋值给vlan_text
        vlan_text = vlan_list.send_command("display vlan")
        return vlan_text
        #字符串切片加工

    def parse_vlan_ids(self,vlan_text):
        vlan_section = vlan_text.split("The VLANs include:", 1)[1]
        #提取出来的vlan10装进集合里面
        vlan_ids = set()
        for item in vlan_section.split(","):
            item = item.strip()
            if item:
                vlan_id = item.split("(", 1)[0].strip()
                vlan_ids.add(int(vlan_id))

        return vlan_ids

#数据做配置对比本地清单与交换机在线配置对比
    def vlan_contrast(self, vlan_plan_param,vlan_ids_param):
            device_vlan_plan = []
            print(vlan_ids_param)
            for vlan_row in vlan_plan_param:
                if int(vlan_row["vlan_id"]) in vlan_ids_param:
                    device_vlan_plan.append(vlan_row)
                    print(f"下发配置表：{vlan_row['device_name']}：设备配置表{self.name}-一致")
                else:
                    device_vlan_plan.append(vlan_row)
                    print(f"下发配置表：{vlan_row['device_name']}：设备配置表{self.name}不一致")
            return device_vlan_plan

