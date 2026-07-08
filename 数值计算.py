import math
from typing import Union

# 基础运算函数
def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("除数不能为0")
    return a / b

def power(a: float, b: float) -> float:
    return a ** b

def sqrt_num(a: float) -> float:
    if a < 0:
        raise ValueError("负数不能开平方")
    return math.sqrt(a)

# 历史记录文件操作
def save_history(record: str, filename: str = "calc_history.txt") -> None:
    with open(filename, "a", encoding="utf-8") as f:
        f.write(record + "\n")

def load_history(filename: str = "calc_history.txt") -> None:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if content:
                print("\n===== 计算历史记录 =====")
                print(content)
                print("========================\n")
            else:
                print("暂无历史记录\n")
    except FileNotFoundError:
        print("暂无历史记录文件\n")

# 清空历史记录
def clear_history(filename: str = "calc_history.txt") -> None:
    with open(filename, "w", encoding="utf-8"):
        pass
    print("已清空所有历史记录\n")

# 工具：自动去掉小数末尾无效.0（添加完整类型注解，消除类型告警）
def format_num(n: float) -> Union[int, float]:
    if n.is_integer():
        return int(n)
    return n

# 菜单界面
def show_calc_menu() -> None:
    print("\n===== 数学计算器 =====")
    print("1. 加法")
    print("2. 减法")
    print("3. 乘法")
    print("4. 除法")
    print("5. 幂运算")
    print("6. 开平方")
    print("7. 查看历史记录")
    print("8. 清空历史记录")
    print("9. 退出程序")
    print("=======================")

# 主程序
if __name__ == "__main__":
    while True:
        show_calc_menu()
        # 处理菜单输入非数字的情况
        try:
            choice = int(input("请选择操作(1-9)："))
        except ValueError:
            print("输入错误！请输入1-9之间的数字\n")
            continue

        # 二元运算：加减乘除幂
        if choice in (1, 2, 3, 4, 5):
            try:
                num1 = float(input("请输入第一个数："))
                num2 = float(input("请输入第二个数："))
                n1 = format_num(num1)
                n2 = format_num(num2)
                res = 0.0
                expr = ""

                if choice == 1:
                    res = add(num1, num2)
                    expr = f"{n1} + {n2} = {format_num(res)}"
                elif choice == 2:
                    res = subtract(num1, num2)
                    expr = f"{n1} - {n2} = {format_num(res)}"
                elif choice == 3:
                    res = multiply(num1, num2)
                    expr = f"{n1} * {n2} = {format_num(res)}"
                elif choice == 4:
                    res = divide(num1, num2)
                    expr = f"{n1} / {n2} = {format_num(res)}"
                elif choice == 5:
                    res = power(num1, num2)
                    expr = f"{n1} ^ {n2} = {format_num(res)}"

                print(f"计算结果：{format_num(res)}")
                save_history(expr)
            except ValueError:
                print("输入错误：请输入有效数字\n")
            except ZeroDivisionError as e:
                print(f"计算错误：{e}\n")

        # 一元运算：开平方（变量重命名为sqrt_n，消除变量遮蔽告警）
        elif choice == 6:
            try:
                num = float(input("请输入要开平方的数："))
                res = sqrt_num(num)
                sqrt_n = format_num(num)
                expr = f"√{sqrt_n} = {format_num(res)}"
                print(f"计算结果：{format_num(res)}")
                save_history(expr)
            except ValueError as e:
                print(f"计算错误：{e}\n")

        # 查看历史
        elif choice == 7:
            load_history()

        # 清空历史
        elif choice == 8:
            clear_history()

        # 退出程序
        elif choice == 9:
            print("计算器已退出，再见！")
            break

        # 输入数字超出1-9这个范围
        else:
            print("输入无效，请选择1~9之间的选项\n")