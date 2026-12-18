from multiprocessing import connection
import csv
#安装pip install netmiko
from netmiko import ConnectHandler


#数据初始化
class H3Cdevice():
    def __init__(self,name,ip,username,password,device_type):
        self.name = name
        self.ip = ip
        self.username = username
        self.password = password
        self.device_type = device_type
#连接交换机
    def connect_method(self):
        connect_list = None
        try:
            connect_list = ConnectHandler(
                device_type = self.device_type,
                host = self.ip,
                username = self.username,
                password = self.password,
            )
            run_config= connect_list.send_command("display current-configuration")
            print(f"交换机名称:{self.name},ip地址:{self.ip}-----交换机连接成功")
            return run_config
        except Exception as e:
            print(f"交换机名称:{self.name},ip地址:{self.ip}------连接失败,{e}")
            raise

        finally:
            if connect_list is not None:
                connect_list.disconnect()


