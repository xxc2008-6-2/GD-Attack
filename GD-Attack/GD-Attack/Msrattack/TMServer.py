#!/usr/bin/python3

import os
import subprocess


def TMServer():
    # 权限检测
    if os.geteuid() != 0:
        print("Error: Root privileges are required to execute this program. Please run it with sudo!")
        return

    # 目标目录路径
    target_dir = "/GD-Attack/GD-Attack/Msrattack"
    # 风险服务器存储文件
    risk_file = "getserver"
    # 标记是否已切换到目标目录
    is_in_target_dir = (os.getcwd() == target_dir)

    cmd_mapping = {
        'a': 'apt-get update',
        'b': 'hping3 -2 -c 1 -p 11211 --rand-source -d 4 --data "stats" {ip}',
        'm': f'Change to the directory: {target_dir}',
        'd': './ADDMSIPADD.py',  # 保持你的思路
        'h': '''echo "Help Information：
q: Exit the program-------------------------------------------------- 退出程序
a: apt-get update --------------------------------------------------- 更新软件包列表
m: Change to the /GD-Attack/GD-Attack/Msrattack directory ----------- 切换工作目录
h: Display this help information ------------------------------------ 帮助命令
d: Add IP addresses ------------------------------------------------- 添加IP地址
b: Detect the risk of Memcached reflection attacks ------------------ 执行检测并记录风险服务器"''',
        'q': 'exit'
    }

    help_text = '''
        a: apt-get update ------------------------------------------------------ 更新软件包列表
        b: Detecting the risk of Memcached reflection attacks ------------------ 探测并记录风险服务器
        h: display help information -------------------------------------------- 显示帮助信息
        m: Change to the /GD-Attack/GD-Attack/Msrattack directory -------------- 切换工作目录
        d: Add IP addresses ---------------------------------------------------- 添加IP地址
        q: Exit the program ---------------------------------------------------- 退出程序
    '''
    print(help_text)

    while True:
        user_input = input("Enter command abbreviation(a/b/d/h/m/q): ").strip().lower()

        if user_input in cmd_mapping:
            if user_input == 'q':
                print("Exiting program...")
                break
            elif user_input == 'd':
                # 调用外部脚本（按你的思路修改）
                try:
                    # 检查脚本是否存在
                    if not os.path.exists("ADDMSIPADD.py"):
                        print("Error: 未找到IP添加模块，请确保ADDMSIPADD.py存在于当前目录")
                        continue  # 不存在则跳过执行

                    # 检查脚本是否有可执行权限，若无则添加
                    if not os.access("ADDMSIPADD.py", os.X_OK):
                        os.chmod("ADDMSIPADD.py", 0o755)  # 添加执行权限

                    # 执行脚本（使用python3显式调用，避免解释器问题）
                    os.system(f"python3 ./ADDMSIPADD.py")

                except Exception as e:
                    print(f"添加IP时出错: {e}")

            elif user_input == 'b':
                # 初始化风险服务器计数
                risk_count = 0
                try:
                    with open('MsIPaddress', 'r', encoding='utf-8') as f:
                        # 清空原有风险文件（每次检测重新记录）
                        open(risk_file, 'w').close()

                        for line in f:
                            ip = line.strip()
                            if not ip:
                                continue

                            ping_result = subprocess.run(
                                ['ping', '-c', '1', '-W', '2', ip],
                                stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE,
                                text=True
                            )

                            if ping_result.returncode != 0:
                                print(f"Memcached服务器 {ip} 不存在或不可达（无法ping通）")
                                continue

                            base_command = cmd_mapping['b']
                            command = base_command.format(ip=ip)
                            print(f"检测Memcached服务器 {ip} 是否存在反射攻击风险...")
                            result = os.system(command)

                            if result == 0:
                                # 存在风险：写入getserver文件，确保每行一个IP
                                with open(risk_file, 'a', encoding='utf-8') as rf:
                                    print(ip, file=rf)
                                risk_count += 1
                                print(f"服务器 {ip} 可能存在反射攻击风险（已记录到 {risk_file}）")
                            else:
                                print(f"服务器 {ip} 未检测到反射攻击风险")

                except FileNotFoundError:
                    print("错误: 文件 'MsIPaddress' 不存在，请先执行 m 命令切换到正确目录")
                except Exception as e:
                    print(f"发生错误: {e}")
                finally:
                    if risk_count == 0 and is_in_target_dir:
                        print("所有服务器均未检测到反射攻击风险")
                    elif risk_count > 0:
                        print(f"检测完成，共发现 {risk_count} 台存在风险的服务器，已记录至 {risk_file}")
            elif user_input == 'm':
                # 切换工作目录
                try:
                    os.chdir(target_dir)
                    print(f"成功切换到目录：{os.getcwd()}")
                    is_in_target_dir = True
                except FileNotFoundError:
                    print(f"错误：目录 {target_dir} 不存在")
                except PermissionError:
                    print(f"错误：没有权限进入目录 {target_dir}")
            else:
                os.system(cmd_mapping[user_input])
        else:
            print("Invalid input, please enter a/b/d/h/m/q (see help for h)")


TMServer()
