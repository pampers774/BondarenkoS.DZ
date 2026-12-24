def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b


while True:
    a = float(input("a: "))
    b = float(input("b: "))
    op = input("operation: ")
    try:
        print(calculate(a, b, op))
    except ZeroDivisionError:
        print("Ошибка деления на ноль")
