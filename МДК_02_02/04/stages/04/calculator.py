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
    try:
        a = float(input("a: "))
        b = float(input("b: "))
    except ValueError:
        print("Ошибка ввода числа")
        continue
    op = input("operation: ")
    if op not in ("+", "-", "*", "/"):
        print("Неизвестная операция")
        continue
    try:
        print(calculate(a, b, op))
    except ZeroDivisionError:
        print("Ошибка деления на ноль")
