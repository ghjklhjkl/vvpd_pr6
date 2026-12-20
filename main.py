"""Практическая работа №4. Работа с двумерными массивами (вариант 16)."""
import numpy as np


def read_int(num, min_value=None):
    """Запрашивает целое число, пока пользователь не введёт корректное."""
    while True:
        text = input(num).strip()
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


def create_array(size, array):
    """Создание массива. Возвращает массив."""
    print("Пункт пока не реализован.")
    return array


def show_array(array):
    """Просмотр созданного массива."""
    print("Пункт пока не реализован.")


def run_functions(array):
    """Выполнение функций."""
    print("Пункт пока не реализован.")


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
