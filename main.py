"""Практическая работа №4. Работа с двумерными массивами (вариант 16)."""
import numpy as np


def read_int(prompt, min_value=None):
    """Запрашивает целое число, пока пользователь не введёт корректное."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue
        if min_value is not None and value < min_value:
            print(f"Ошибка: число должно быть не меньше {min_value}.")
            continue
        return value


def input_size():
    """Ввод размера массива. Возвращает кортеж (высота, ширина)."""
    width = read_int("Введите количество элементов по ширине (столбцов): ", 1)
    height = read_int("Введите количество элементов по высоте (строк): ", 1)
    print(f"Размер массива установлен: {height} x {width} (строк x столбцов).")
    return height, width


def input_array(size):
    """Заполняет массив вручную по строкам."""
    height, width = size
    array = np.zeros(size, dtype=int)
    for row in range(height):
        for column in range(width):
            while True:
                try:
                    array[row, column] = read_int(f"Элемент [{row}][{column}]: ")
                    break
                except OverflowError:
                    print("Ошибка: число слишком большое по модулю. Повторите ввод.")
    return array


def create_array(size, array):
    """Создание массива."""
    if size is None:
        print("Сначала задайте размер массива (пункт 1).")
        return array
    while True:
        print()
        print("--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите вариант: ").strip()
        if choice == "1":
            new_array = input_array(size)
            print("Массив создан вручную.")
            return new_array
        elif choice == "2":
            print("Массив создан автоматически (случайные числа от 0 до 100).")
            return np.random.randint(0, 101, size=size)
        elif choice == "3":
            return array
        else:
            print("Ошибка: выберите пункт от 1 до 3.")


def show_array(array):
    """Просмотр созданного массива."""
    if array is None:
        print("Массив ещё не создан (пункты 1 и 2).")
        return
    print("Созданный массив:")
    print(array)


def sum_odd_indices(array):
    """Суммирует элементы с нечётными индексами строки и столбца."""
    return array[1::2, 1::2].sum()


def sums_rows_and_columns(array):
    """Возвращает суммы сначала по строкам, затем по столбцам."""
    return array.sum(axis=1), array.sum(axis=0)


def sum_above_diagonal(array):
    """Суммирует элементы строго выше главной диагонали."""
    return np.triu(array, k=1).sum()


def count_negative_below_diagonal(array):
    """Считает отрицательные элементы строго ниже главной диагонали."""
    return np.count_nonzero(np.tril(array, k=-1) < 0)


def swap_first_last_column(array):
    """Возвращает копию массива с переставленными крайними столбцами."""
    result = array.copy()
    result[:, [0, -1]] = array[:, [-1, 0]]
    return result


def transpose_array(array):
    """Возвращает копию матрицы, в которой строки и столбцы поменялись местами."""
    return array.T.copy()


def print_sum(total):
    print(f"Сумма: {total}")


def print_count(count):
    print(f"Количество: {count}")


def print_row_and_column_sums(sums):
    row_sums, column_sums = sums
    for index, total in enumerate(row_sums):
        print(f"Сумма строки {index}: {total}")
    for index, total in enumerate(column_sums):
        print(f"Сумма столбца {index}: {total}")


# Буква, название, функция расчёта и способ вывода результата.
OPERATIONS = (
    ("а", "Сумма элементов, у которых оба индекса нечётные",
     sum_odd_indices, print_sum),
    ("б", "Сумма элементов каждого столбца и каждой строки",
     sums_rows_and_columns, print_row_and_column_sums),
    ("в", "Сумма элементов выше главной диагонали",
     sum_above_diagonal, print_sum),
    ("г", "Количество отрицательных элементов ниже главной диагонали",
     count_negative_below_diagonal, print_count),
    ("д", "Поменять местами первый и последний столбец",
     swap_first_last_column, print),
    ("е", "Транспонирование матрицы", transpose_array, print),
)


def run_functions(array):
    """Запрашивает операцию по букве или номеру и выводит результат."""
    if array is None:
        print("Массив ещё не создан (пункты 1 и 2).")
        return

    while True:
        print()
        print("--- Функции ---")
        for letter, title, _, _ in OPERATIONS:
            print(f"{letter}) {title}")
        print("0. Назад")
        choice = input("Выберите функцию (букву или номер): ").strip().lower()
        if choice == "0":
            return

        for number, (letter, title, calculate, display) in enumerate(OPERATIONS, start=1):
            if choice in (letter, str(number)):
                print()
                print(f"Результат функции {letter}) {title}:")
                result = calculate(array)
                display(result)
                break
        else:
            print("Ошибка: такой функции нет.")


def main():
    size = None
    array = None
    while True:
        print()
        print("===== МЕНЮ =====")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            size = input_size()
            array = None
        elif choice == "2":
            array = create_array(size, array)
        elif choice == "3":
            show_array(array)
        elif choice == "4":
            run_functions(array)
        elif choice == "5":
            print("Работа программы завершена.")
            break
        else:
            print("Ошибка: выберите пункт от 1 до 5.")


if __name__ == "__main__":
    main()
