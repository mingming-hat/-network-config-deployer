#个人笔记
- 定义清单读取
- main 进行清单读取，把清单内容格式转换成字典的键值格式，赋值给新的变量，
- for循环取出字典，H3Cdevice解包创建新的对象h3c_object
- 调用对象方法，backup_argument = h3c_object.connect_method() 把他结果赋值给新的实参，
- 
- 创建备份对象backup_object = H3cbackup()
- 调用内粉对象并传递3个参数backup_object.backup_method(h3c_object.name,h3c_object.ip,backup_argument)
- backup.py拿到数据进行备份加工
- 