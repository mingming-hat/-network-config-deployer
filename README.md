#个人学习笔记,持续开发中，尽量做到功能解耦
# network-config-deployer 开发笔记

## 当前流程
- 读取 `config/devices.csv` 设备清单（csv.DictReader）
- `main.py` 负责调度：循环取出每一行字典，用 `H3Cdevice(**i)` 解包创建对象
- 调用 `h3c_object.connect_method()` 连接设备，返回配置结果 `backup_argument`
- 创建备份对象 `backup_object = H3cbackup()`
- 调用 `backup_object.backup_method(h3c_object.name, h3c_object.ip, backup_argument)` 传 3 个参数
- `backup.py` 拿到参数后，按设备名+时间写入 `backups/` 目录
- 增加了deploy 校验规则，以及vlans清单列表
- 增加了alarm 企业微信推送模块，增加计数器，秘钥放本地开发虚拟环境key
- 新增了企业微信推送时间显示，以及推送合并处理，try与except的异常处理

## 踩过的坑
- Netmiko 的 `ConnectHandler` 不认 `name`，且地址参数叫 `host` 不是 `ip`
- 新版 Paramiko 删了 SHA-1 kex 算法，连老 H3C 会报 `IncompatiblePeer`，降级 paramiko 解决
- `h3c.connect()` 里 `self` 本身就是对象，不需要再 `h3c.connect(h3c)` 重复传
- 数据传参,数据流,命名规则统一形参统一加_param 
- 企业微信推送字符拼接，mian文件里做成功失败判断，重复调用问题，alarm文件计数器分开计算成功或者失败问题,传参问题，
- 通过backup.py的return返回结果交给main里,再由main传给alarm做推送
- 企业微信异常不能返回none,要用raise把异常抛出调用出main，做异常处理