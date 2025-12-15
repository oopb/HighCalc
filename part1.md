## 第一题

### Taylor展式

使用**Taylor展开式**，即 $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\dots+\frac{x^n}{n!}+\dots$ ​来计算和逼近e。

当x=1时，得到：$e = 1 + 1 + \frac{1}{2!} + \frac{1}{3!} + \dots$

相对误差为$\frac{|e^*-e|}{e}$，其中，$e^*$表示当前计算结果。当误差小于1.0E−8时，迭代停止，得到最终计算结果。

```python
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

```

运行程序结果如下：

```

迭代次数: 12
与math.e的相对误差: 8.316106763523327e-10
与math.e的绝对误差: 2.260552189881082e-09
计算得到的e值为: 2.718281826198493

进程已结束，退出代码为 0

```

### 特殊极限

使用**特殊极限** $e =lim_{x→0}(1+x)^{\frac{1}{x}}$​ 来计算和逼近e。

对于数值计算，我们选取 x 值逐渐趋近于 0，如 $x = \frac{1}{n}$，计算：$e \approx (1 + \frac{1}{n})^n$

相对误差为$\frac{|e^*-e|}{e}$，其中，$e^*$表示当前计算结果。当误差小于1.0E−8时，迭代停止，得到最终计算结果。

```python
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

```

运行程序结果如下：

```

迭代次数: 35786396
与math.e的相对误差: 9.999004554437736e-09
与math.e的绝对误差: 2.7180112383007327e-08
计算得到的e值为: 2.7182818012789327

进程已结束，退出代码为 0

```

### 稳定性和效率

#### 稳定性分析

  * **Taylor 展开式**：计算过程中可能面临大数阶乘导致的溢出问题，但对于较小阶数时十分稳定，且误差可以直接由 $\frac{1}{n!}$ 控制，适合高精度计算。
  * **特殊极限公式**：涉及幂运算，当 n 很大时，可能引发浮点误差累积或指数计算的不稳定性。但整体误差收敛较快。

#### 收敛效率

  - **Taylor 展开式**：属于幂级数展开，仅需累加 **12** 项即可达到误差小于 $10^{-8}$，收敛速度极快。误差随着 $\frac{1}{n!}$ 以阶乘速度减少，是高阶快速收敛的算法。
  - **特殊极限公式**：收敛速度较慢，需要非常大的 n 才能达到高精度，但实现简单。需要 **35786396** 次迭代才能达到误差小于 $10^{-8}$​，收敛速度较慢，效率较低。

#### 误差分析

采用**特殊极限方法**的误差$ε_n =e - ( 1+ \frac{1}{n} )^n ∼ \frac{e}{2n}$，而由“拉格朗日余项”可知，**Taylor展式算法**的误差为$ε_n (e^*)∼ \frac{1}{n!n}$，将二者的比值取极限易得$lim_{n→∞} \frac{1}{n!n} / \frac{e}{2n} =0$，由此可得后者比前者收敛速度更快，符合前面实验得到的结果。

#### 对比结论

* **Taylor 展开式** 优于 **特殊极限公式**，无论是稳定性还是效率，均表现更优。

* 特殊极限公式虽简单直观，但在高精度需求场景中不够高效。
