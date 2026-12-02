import math


def find_three_squares(n):
    for x in range(1, math.isqrt(n) + 1):
        rem1 = n - x * x
        for y in range(x, math.isqrt(rem1) + 1):
            rem2 = rem1 - y * y
            if rem2 > 0:
                z = math.isqrt(rem2)
                if z * z == rem2:
                    return (x, y, z)
    return None


n = int(input("Введите натуральное число n: "))
result = find_three_squares(n)

if result:
    x, y, z = result
    print(f"Можно представить: {n} = {x}² + {y}² + {z}²")
    print(f"Тройка чисел (x, y, z): {x}, {y}, {z}")
else:
    print(
        f"Число {n} нельзя представить в виде суммы."
    )
