import csv
#读vlans文件，return以字典的方式，返回load_vlan_play
def load_vlan_plan(path="../config/vlans.csv"):
    with open(path,newline="",encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))
#函数赋值新的变量
row = load_vlan_plan()
#定义函数接收变量row,做数据校验
def validate_vlan_plan(row_param,vlan_id=None):
    for i in row_param:
        if i["state"] not in("present","absent"):
            raise ValueError(f"不支持的state:{i['state']}")
        try:
            vlan_id = int(i["vlan_id"])
        except ValueError as e:
            raise ValueError(f"vlan id 必须是整数:{i.get('vlan_id')}")
        if not 1 <= vlan_id <= 4094:
            raise ValueError(f"VLAN ID 必须在 1–4094 之间：{vlan_id}")
        return row_param
ripe = validate_vlan_plan(row)
print(ripe)

