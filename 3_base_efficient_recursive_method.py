def pow(b, n):
    if b < 0 or n < 0:
        return "Error: This function only works for positive numbers."
    elif b == 0:
        return 0
    elif b == 1 or n == 0:
        return 1
    elif n == 1:
        return b
    temp = pow(b, n // 2)
    if n % 2 == 0:
        return temp * temp
    else:
        return b * temp * temp


base = int(input("Enter base: "))
power = int(input("Enter power: "))
result = pow(base, power)
print(f"The result of {base}^{power}: {result}")