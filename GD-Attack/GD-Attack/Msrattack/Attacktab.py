import os

def Attackall():
    cmd_camping = {
        'a': 'cd /GD-Attack/Mall-RAScript/ && pwd',
        'c': 'cp -a /GD-Attack/GD-Attack/Msrattack/getserver /GD-Attack/Mall-RAScript/getserver',
        'b': 'cd /GD-Attack/Mall-RAScript/ && ./Tabportattack',
        'q': 'exit',
        'h': '''echo "Help Information：
a: cd /GD-Attack/Mall-RAScript/ ------------------------------------------------------------------ 进入攻击程序目录
c: cp -a /GD-Attack/GD-Attack/Msrattack/getserver /GD-Attack/Mall-RAScript/getserver ------------- 复制反射源文件到目标路径
b: cd /GD-Attack/Mall-RAScript/ && ./Tabportattack ----------------------------------------------- 执行攻击脚本
q: exit ------------------------------------------------------------------------------------------ 退出程序
h: Display help information ---------------------------------------------------------------------- 显示帮助信息
        '''
    }

    user_help = '''
        a: cd /GD-Attack/Mall-RAScript/ ------------------------------------------------------------------ 进入攻击程序目录
        c: cp -a /GD-Attack/GD-Attack/Msrattack/getserver /GD-Attack/Mall-RAScript/getserver ------------- 复制反射源文件到目标路径
        b: cd /GD-Attack/Mall-RAScript/ && ./Tabportattack ---------------------------------------------------- 执行攻击脚本
        q: exit ------------------------------------------------------------------------------------------ 退出程序
        h: Display help information ---------------------------------------------------------------------- 显示帮助信息
    '''
    print(user_help)
    print('Enter H to view function help.')

    while True:
        user_input = input('Start Attack(a/b/q/h):').strip().lower()

        if user_input in cmd_camping:
            if user_input == 'q':
                print("Exiting program...")
                break
            elif user_input == 'h':
                print(user_help)
            else:
                return_code = os.system(cmd_camping[user_input])
                # 区分正常终止和真正的执行失败
                if return_code != 0:
                    if return_code == 2:
                        print("脚本已通过 Ctrl+C 手动终止")
                    else:
                        print(f"命令执行失败，返回代码: {return_code}")
        else:
            print(f"未知命令: {user_input}")

Attackall()
