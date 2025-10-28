import socket
import re
import argparse
import platform
import os
import sys
import io


def change_default_encoding():
    """判断是否在 windows git-bash 下运行，是则使用 utf-8 编码"""
    if platform.system() == 'Windows':
        terminal = os.environ.get('TERM')
        if terminal and 'xterm' in terminal:
            sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')
            sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')



def send_wol(mac_address, broadcast_address='255.255.255.255', port=9):
    """
    发送Wake-on-LAN魔法包
    :param mac_address: 目标设备的MAC地址（字符串）
    :param broadcast_address: 广播地址（默认255.255.255.255）
    :param port: 目标端口（默认9）
    """
    # 验证并清理MAC地址
    mac = re.sub(r'[^0-9A-Fa-f]', '', mac_address)
    if len(mac) != 12:
        raise ValueError("无效的MAC地址格式")
    
    # 将MAC地址转换为字节序列
    try:
        mac_bytes = bytes.fromhex(mac)
    except ValueError:
        raise ValueError("MAC地址包含无效字符")
    
    # 构建Magic Packet（6字节FF + 16次重复MAC地址）
    magic_packet = b'\xff' * 6 + mac_bytes * 16
    
    # 创建UDP套接字并发送数据包
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.sendto(magic_packet, (broadcast_address, port))

def main():
    parser = argparse.ArgumentParser(description='发送Wake-on-LAN魔法包')
    parser.add_argument('mac', help='目标设备的MAC地址（格式：00:11:22:33:44:55、00-11-22-33-44-55）')
    parser.add_argument('-b', '--broadcast', default='255.255.255.255',
                        help='广播地址（默认：255.255.255.255）')
    parser.add_argument('-p', '--port', type=int, default=9,
                        help='目标端口（默认：9, 可选：7、9）')
    
    args = parser.parse_args()
    
    try:
        send_wol(args.mac, args.broadcast, args.port)
        print(f"已发送唤醒包到 {args.mac}")
    except Exception as e:
        print(f"错误：{str(e)}")

if __name__ == "__main__":
    change_default_encoding()
    main()
