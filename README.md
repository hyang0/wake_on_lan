# wake_on_lan

Python 版网络唤醒工具

## 注意事项：

目标设备必须：

1. 支持Wake-on-LAN
1. 在BIOS/UEFI中启用WOL
1. 连接有线网络
1. 处于睡眠/关机状态（电源未断开）
1. 需要在同一局域网中运行

实例：

```bash

$ python wake_on_lan.py -h
usage: wake_on_lan.py [-h] [-b BROADCAST] [-p PORT] mac

发送Wake-on-LAN魔法包

positional arguments:
  mac                   目标设备的MAC地址（格式：00:11:22:33:44:55、00-11-22-33-44-55）

options:
  -h, --help            show this help message and exit
  -b, --broadcast BROADCAST
                        广播地址（默认：255.255.255.255）
  -p, --port PORT       目标端口（默认：9, 可选：7、9）
 
$ python wake_on_lan.py 00:11:22:33:44:55

```
