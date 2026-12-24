"""Сумма, разность и произведение двух чисел."""

def main():
    try:
        a = float(input("Первое число: "))
        b = float(input("Второе число: "))
    except ValueError:
        print("Ошибка: нужно ввести число")
        return
    print("Сумма:", a + b)
    print("Разность:", a - b)
    print("Произведение:", a * b)


if __name__ == "__main__":
    main()
