import math


def calculate_e(precision):
    # 初始化 e 的值为 1
    e = 1
    # 初始化阶乘的值为 1
    factorial = 1
    # 初始化迭代计数器 i 为 1
    i = 1
    # 如果当前项小于精度要求，结束循环
    while abs(e - math.e) / abs(math.e) > precision:
        # 计算当前 i 的阶乘
        factorial *= i
        # 计算当前项的值
        term = 1 / factorial
        # 将当前项的值加到 e 上
        e += term
        # 迭代计数器加 1
        i += 1

    print(f"迭代次数: {i}")
    print(f"与math.e的相对误差: {abs(e - math.e) / abs(math.e)}")
    print(f"与math.e的绝对误差: {abs(e - math.e)}")

    # 返回计算得到的 e 的值
    return e


if __name__ == "__main__":
    precision = -8
    e_value = calculate_e(10 ** precision)
    print(f"计算得到的e值为: {e_value}")
