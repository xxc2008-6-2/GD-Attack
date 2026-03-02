import re

def INPUTIPADDRESS():
    user_help = '''
        H     Check the functions of the options ------------------------------------------------------------- 查看功能帮助
        I     Enter the IP addresses of Memcached servers that may be at risk of reflection attacks ---------- 输入可能存在反射攻击风险的Memcached服务器IP地址
        C     Delete the IP address of the Memcached server. ------------------------------------------------- 删除Memcached服务器的IP地址
        R     Read the file content -------------------------------------------------------------------------- 读取文件内容
        Q     Quit ------------------------------------------------------------------------------------------- 退出
    '''
    print(user_help)
    print('Enter H to view function help.')

    while True:
        user_input = input('Enter IP address(H/I/C/R/Q):').strip().upper()  # 修改了提示中的命令列表

        if user_input == 'H':
            print(user_help)

        elif user_input == 'I':
            # 使用追加模式打开文件，确保文件存在
            with open('MsIPaddress', 'a', encoding='utf-8') as MSIPAD:
                print('Input completed. Enter Q to exit input.')

                while True:
                    IPAddress = input('Please enter the IP addresses of Memcached servers that may be at risk of reflection attacks(Enter Q to exit input):').strip()

                    # 检查是否退出输入模式
                    if IPAddress.upper() == 'Q':
                        print('Exit IP input mode')
                        break

                    # IP地址格式验证
                    if not validate_ip(IPAddress):
                        print("不符合IP地址规范，请重新输入。")
                        continue

                    # 写入IP地址并换行
                    MSIPAD.write(IPAddress + '\n')
                    print(f'IP address {IPAddress} has been added.')

        elif user_input == 'R':
            try:
                with open('MsIPaddress', 'r', encoding='utf-8') as f:
                    content = f.read()
                    if content:
                        print("当前Memcached服务器IP列表：")
                        print(content)
                    else:
                        print("文件为空")
            except FileNotFoundError:
                print("文件不存在")

        elif user_input == 'C':
            print('Input completed. Enter Q to exit input.')
            IPAddress_CUT = input('Please enter the IP address of the Memcached server you want to delete(Enter Q to exit input):').strip()

            if IPAddress_CUT.upper() == 'Q':
                print('Exit IP input mode')
                continue  # 直接回到主循环

            try:
                # 读取所有行
                with open('MsIPaddress', 'r', encoding='utf-8') as f:
                    lines = f.readlines()

                # 过滤掉要删除的IP
                new_lines = [line for line in lines if line.strip() != IPAddress_CUT]

                # 如果没有变化，说明IP不存在
                if len(new_lines) == len(lines):
                    print(f"IP address {IPAddress_CUT} not found.")
                else:
                    # 写回文件
                    with open('MsIPaddress', 'w', encoding='utf-8') as f:
                        f.writelines(new_lines)
                    print(f"IP address {IPAddress_CUT} has been deleted.")

            except FileNotFoundError:
                print("The IP address file does not exist yet.")

        elif user_input == 'Q':
            print('Quit the program.')
            break

        else:
            print('Command not found')

def validate_ip(ip):
    """验证IP地址格式是否合法"""
    pattern = r'^((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
    return re.match(pattern, ip) is not None

INPUTIPADDRESS()
