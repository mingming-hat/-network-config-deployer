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

            for vlan_row in vlan_plan_param:
                if vlan_row["device_name"] != self.name:
                    print(f"当前设备不存在跳过")
                    continue
                    #本地清单表
                vlan_id = int(vlan_row["vlan_id"])
                if int(vlan_row["vlan_id"]) not in vlan_ids_param:
                    print(f"VLAN {vlan_id} vlan不在列表里")
                    device_vlan_plan.append(vlan_id)
                    print(f"VLAN {vlan_row['state']} 当前状态执行添加vlan")
                else:
                    print(f"vlan已在不加入")
            return device_vlan_plan
#vlan下发配置
    def vlan_command(self,device_vlan_plan):
        vlan_send = ConnectHandler(
            device_type=self.device_type,
            host=self.ip,
            username=self.username,
            password=self.password,
        )

# 进入系统视图并批量下发（推荐用 send_config_set，自动处理模式）
        cmds = []
        for vid in device_vlan_plan:
            cmds.append(f"vlan {vid}")
            print("准备下发：", cmds)
        if cmds:
            command_accees= vlan_send.send_config_set(cmds)
            print(f"vlan{device_vlan_plan}成功下发")
            # 保存配置（华为/H3C按需处理 y/n）
            vlan_send.send_command("save")
            return command_accees
