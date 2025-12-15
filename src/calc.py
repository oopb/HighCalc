def high_add(a: str, b: str) -> str:
    # 对齐小数点
    if '.' not in a:
        a += '.0'
    if '.' not in b:
        b += '.0'
    a_int, a_dec = a.split('.')
    b_int, b_dec = b.split('.')

    # 补齐小数部分长度
    max_dec_len = max(len(a_dec), len(b_dec))
    a_dec = a_dec.ljust(max_dec_len, '0')
    b_dec = b_dec.ljust(max_dec_len, '0')

    # 小数部分相加
    dec_sum = str(int(a_dec) + int(b_dec))
    if len(dec_sum) > max_dec_len:
        carry = 1
        dec_sum = dec_sum[1:]
    else:
        carry = 0

    # 整数部分相加
    int_sum = str(int(a_int) + int(b_int) + carry)

    # 拼接结果
    return f"{int_sum}.{dec_sum}".rstrip('0').rstrip('.')


def high_sub(a: str, b: str) -> str:
    # 对齐小数点
    if '.' not in a:
        a += '.0'
    if '.' not in b:
        b += '.0'
    a_int, a_dec = a.split('.')
    b_int, b_dec = b.split('.')

    # 补齐小数部分长度
    max_dec_len = max(len(a_dec), len(b_dec))
    a_dec = a_dec.ljust(max_dec_len, '0')
    b_dec = b_dec.ljust(max_dec_len, '0')

    # 转换为整数部分和小数部分
    a_num = int(a_int + a_dec)
    b_num = int(b_int + b_dec)

    # 计算差值
    result = str(a_num - b_num)

    # 处理结果
    int_part = result[:-max_dec_len] or '0'
    dec_part = result[-max_dec_len:].lstrip('0') or '0'
    return f"{int_part}.{dec_part}".rstrip('0').rstrip('.')


def high_mul(a: str, b: str) -> str:
    # 去掉小数点，计算总的小数位数
    a_dec_len = len(a.split('.')[-1]) if '.' in a else 0
    b_dec_len = len(b.split('.')[-1]) if '.' in b else 0
    total_dec_len = a_dec_len + b_dec_len

    a = a.replace('.', '')
    b = b.replace('.', '')

    # 转换为整数并相乘
    result = str(int(a) * int(b))

    # 插入小数点
    if total_dec_len > 0:
        result = result.zfill(total_dec_len + 1)
        result = result[:-total_dec_len] + '.' + result[-total_dec_len:]

    return result.rstrip('0').rstrip('.')


def high_div(a: str, b: str, precision: int = 50) -> str:
    # 去掉小数点，记录小数部分位数
    a_dec_len = len(a.split('.')[-1]) if '.' in a else 0
    b_dec_len = len(b.split('.')[-1]) if '.' in b else 0
    total_dec_len = a_dec_len - b_dec_len

    # 去除小数点并转为整数
    a = a.replace('.', '')
    b = b.replace('.', '')

    # 转换为整数
    dividend = int(a)
    divisor = int(b)

    # 检查除数是否为零
    if divisor == 0:
        raise ValueError("除数不能为零")

    # 扩大被除数以保证足够精度
    dividend *= 10 ** precision

    # 整数除法
    quotient = dividend // divisor

    # 将结果转为字符串
    quotient_str = str(quotient)

    # 计算小数点的位置
    decimal_index = len(quotient_str) - precision - total_dec_len

    if decimal_index <= 0:
        # 小数部分占主导，前补零
        quotient_str = "0." + "0" * (-decimal_index) + quotient_str
    else:
        # 标准情况
        quotient_str = quotient_str[:decimal_index] + "." + quotient_str[decimal_index:]

    # 截取到指定精度
    if '.' in quotient_str:
        int_part, dec_part = quotient_str.split('.')
        dec_part = dec_part[:precision]
        result = f"{int_part}.{dec_part}".rstrip('0').rstrip('.')
    else:
        result = quotient_str

    return result
