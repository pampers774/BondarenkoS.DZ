"""Учебный калькулятор: вычисления отделены от ввода и вывода."""
import math
import os


def add(a, b):
    """Вернуть сумму."""
    return a + b


def subtract(a, b):
    """Вернуть разность."""
    return a - b


def multiply(a, b):
    """Вернуть произведение."""
    return a * b


def divide(a, b):
    """Для конечных чисел вернуть a / b; нулевой b вызывает исключение."""
    return a / b


def power(a, b):
    """Вернуть a в степени b по правилам Python."""
    return a ** b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "**": power,
}


def calculate(a, b, operation):
    """Выполнить поддерживаемую операцию; иначе вызвать ValueError."""
    if operation not in OPERATIONS:
        raise ValueError("Неизвестная операция")
    return OPERATIONS[operation](a, b)


def parse_number(text):
    """Преобразовать конечное вещественное число с точкой или запятой."""
    value = float(text.strip().replace(",", "."))
    if not math.isfinite(value):
        raise ValueError("Введите конечное число")
    return value


def format_result(value):
    """Общее форматирование результата без изменения интерфейса."""
    return f"Результат: {value}"


def show_sum(a, b):
    """Учебный публичный интерфейс для демонстрации рефакторинга."""
    return format_result(add(a, b))


def show_division(a, b):
    """Сохранить формат строки и исключения divide."""
    return format_result(divide(a, b))


def format_history(history):
    """Сохранить текст пустой истории, порядок записей и разделитель строк."""
    return "\n".join(history) if history else "История пуста"


def run(input_fn=input, output_fn=print):
    """Работать в цикле; q завершает программу, h показывает историю."""
    history = []
    output_fn("Калькулятор: +, -, *, /, **; h — история; q — выход")
    while True:
        try:
            text = input_fn("Первое число (h/q): ").strip()
            if text.lower() == "q":
                break
            if text.lower() == "h":
                output_fn(format_history(history))
                continue
            a = parse_number(text)
            b = parse_number(input_fn("Второе число: "))
            operation = input_fn("Операция: ").strip()
            value = calculate(a, b, operation)
            line = f"{a} {operation} {b} = {value}"
            history.append(line)
            output_fn(format_result(value))
        except ZeroDivisionError:
            output_fn("Ошибка: деление на ноль недопустимо")
        except (ValueError, OverflowError) as error:
            output_fn(f"Ошибка: {error}")
        except (EOFError, KeyboardInterrupt):
            output_fn("Завершение ввода")
            break
    return history


if __name__ == "__main__":
    run()
