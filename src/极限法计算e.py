import math


def calculate_e(tolerance, cnt=0):
    x = 1.0
    e_current = (1 + 1 / x) ** x

    while abs(e_current - math.e) / abs(math.e) > tolerance:
        cnt += 1
        x += 1
        e_current = (1 + 1 / x) ** x

    print(f"迭代次数: {cnt}")
    print(f"与math.e的相对误差: {abs(e_current - math.e) / abs(math.e)}")
    print(f"与math.e的绝对误差: {abs(e_current - math.e)}")
    return e_current


if __name__ == "__main__":
    tolerance = -8
    e_value = calculate_e(10 ** tolerance)
    print(f"计算得到的e值为: {e_value}")
