def get_float_input(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt).replace(',', '.'))
        except ValueError:
            print("Ошибка! Пожалуйста, введите корректное число. Предыдущие данные сохранены.")


def calculate_triangle_area():
    print("\n--- Задание 2: Площадь треугольника ---")
    print("Введите координаты вершин треугольника:")
    x1 = get_float_input("x1: ")
    y1 = get_float_input("y1: ")
    x2 = get_float_input("x2: ")
    y2 = get_float_input("y2: ")
    x3 = get_float_input("x3: ")
    y3 = get_float_input("y3: ")

    area = 0.5 * abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    if area == 0:
        print("Точки лежат на одной прямой, такой треугольник не существует (площадь = 0).")
    else:
        print(f"Площадь треугольника равна: {area:.2f}")


def check_even_odd(number: int):
    print("\n--- Задание 3: Проверка на чётность ---")
    if number % 2 == 0:
        print(f"Число {number} — чётное.")
    else:
        print(f"Число {number} — нечётное.")


def find_min_abs(a: float, b: float, c: float):
    print("\n--- Задание 4: Меньшее по модулю число ---")
    abs_a = a if a >= 0 else -a
    abs_b = b if b >= 0 else -b
    abs_c = c if c >= 0 else -c

    min_val = a
    min_abs = abs_a

    if abs_b < min_abs:
        min_abs = abs_b
        min_val = b

    if abs_c < min_abs:
        min_abs = abs_c
        min_val = c

    print(f"Из чисел ({a}, {b}, {c}) меньшее по модулю: {min_val} (модуль = {min_abs})")


if __name__ == "__main__":
    calculate_triangle_area()
    check_even_odd(42)
    check_even_odd(17)
    find_min_abs(-10.5, 3.2, -2.1)
