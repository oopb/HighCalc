from calc import high_add, high_sub, high_mul, high_div

a = "1234.5678"
b = "0.001234"

print("加法:", high_add(a, b))
print("减法:", high_sub(a, b))
print("乘法:", high_mul(a, b))
print("除法:", high_div(a, b, precision=50))
