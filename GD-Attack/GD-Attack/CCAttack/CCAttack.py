#!/usr/bin/python3

def dependence():
    import os

    # 命令映射：键为简短输入，值为对应的实际命令
    cmd_mapping = {
        'a': 'apt-get update',  # 更新软件包列表
        'b': 'apt-get install wine wine64 winetricks',  # 安装wine工具
        'm': 'apt-get install wine32 ',  # 安装wine32工具
        'g': 'apt-get install libwine',  # 安装libwine工具
        'w': 'dpkg --add-architecture i386 && apt-get update && apt-get install wine32:i386',  # 新增：启用multiarch并安装wine32
        'c': 'wine /GD-Attack/CC-bin/CC-Attack.exe',  # 执行攻击器
        'd': 'cd /GD-Attack/CC-bin/ && pwd',  # 进入目录并显示当前路径
        'h': 'echo "Help Information：'
             '\na: apt-get update' '------------------------------------------------- 更新软件包列表'
             '\nb: apt-get install wine wine64 winetricks' '------------------------- 安装wine工具'
             '\nm: apt-get install wine32 ' '---------------------------------------- 安装wine32工具'
             '\ng: apt-get install libwine' '---------------------------------------- 安装libwine工具'
             '\nw: Enable multiarch and install wine32:i386' '----------------------- 新增：启用multiarch并安装wine32'
             '\nc: wine /GD-Attack/CC-bin/CC-Attack.exe' '--------------------------- 执行攻击器'
             '\nd: cd /GD-Attack/CC-bin/ && pwd' '----------------------------------- 进入目录并显示当前路径'
             '\nh: Display this help information' '---------------------------------- 帮助命令'
             '\nq: Exit the program" "----------------------------------------------- 退出程序"',
        'q': 'exit'  # 退出程序
    }
    print('''
        a :  apt-get update  -------------------------------------------------------- 更新软件包列表
        b :  apt-get install wine wine64 winetricks  -------------------------------- 安装wine工具
        m :  apt-get install wine32  ------------------------------------------------ 安装wine32工具
        g :  apt-get install libwine  ----------------------------------------------- 安装libwine工具
        w :  Enable multiarch and install wine32:i386  ------------------------------ 新增：启用multiarch并安装wine32
        c :  wine /GD-Attack/CC-bin/CC-Attack.exe  ---------------------------------- 执行攻击器
        d :  cd /GD-Attack/CC-bin/ && pwd  ------------------------------------------ 进入目录并显示当前路径
        h :  Display this help information  ----------------------------------------- 帮助命令
        q :  exit  ------------------------------------------------------------------ 退出程序
    ''')

    # 持续接收用户输入，直到选择退出
    while True:
        user_input = input("Enter command abbreviation(a/b/m/g/w/c/d/h/q): ").strip().lower()
        # 查找并执行对应命令
        if user_input in cmd_mapping:
            if user_input == 'q':
                print("Exiting program...")
                break
            # 执行命令
            os.system(cmd_mapping[user_input])
        else:
            print("Invalid input, please enter a/b/m/g/w/c/d/h/q (see help for h)")


dependence()