
import random
import numpy as np

def input_size():
    """1. Ввод размера массива"""
    try:
        rows = int(input("Введите количество строк (высота): "))
        cols = int(input("Введите количество столбцов (ширина): "))
        if rows <= 0 or cols <= 0:
            print("Размеры должны быть положительными числами.")
            return None, None
        return rows, cols
    except ValueError:
        print("Ошибка ввода. Пожалуйста, введите целые числа.")
        return None, None

def create_array(rows, cols):
    """2. Создание массива"""
    while True:
        print("\nСпособ создания массива:")
        print("1. Вручную")
        print("2. Автоматически (случайные числа от 0 до 100)")
        print("3. Назад")
        choice = input("Выберите пункт: ")

        if choice == '1':
            arr = np.zeros((rows, cols), dtype=int)
            print(f"Введите элементы массива ({rows}x{cols}):")
            for i in range(rows):
                for j in range(cols):
                    while True:
                        try:
                            val = int(input(f"Элемент [{i}][{j}]: "))
                            arr[i, j] = val
                            break
                        except ValueError:
                            print("Введите целое число.")
            print("Массив успешно создан вручную!")
            return arr
        elif choice == '2':
            arr = np.random.randint(0, 101, size=(rows, cols))
            print("Массив успешно создан автоматически:")
            print(arr)
            return arr
        elif choice == '3':
            return None
        else:
            print("Неверный выбор. Попробуйте снова.")

def view_array(arr):
    """3. Просмотр созданного массива"""
    if arr is None:
        print("\nМассив еще не создан! Сначала создайте массив (пункт 2).")
    else:
        print("\nТекущий массив:")
        print(arr)

# ==========================================
# РЕАЛИЗАЦИЯ ФУНКЦИЙ ДЛЯ 4 ВАРИАНТА
# ==========================================

def task_10_func(arr):
    """Задание 1 (Функция №10): Вычислить произведение элементов ниже главной диагонали"""
    print("\n--- Выполнение функции №10 ---")
    rows, cols = arr.shape
    below_elements = [arr[i, j] for i in range(rows) for j in range(cols) if i > j]

    if not below_elements:
        print("Элементов ниже главной диагонали нет (матрица слишком мала).")
        return

    product = 1
    for x in below_elements:
        product *= x

    print(f"Элементы ниже главной диагонали: {below_elements}")
    print(f"Произведение элементов ниже главной диагонали: {product}")

def task_16_func(arr):
    """Задание 2 (Функция №16): Вывести номера строк, в которых есть хотя бы один элемент, равный 10"""
    print("\n--- Выполнение функции №16 ---")
    found_rows = []
    for i, row in enumerate(arr):
        if 10 in row:
            found_rows.append(i)

    if found_rows:
        print(f"Номера строк (индексы с 0), содержащих число 10: {found_rows}")
        print(f"Номера строк (в привычной нумерации с 1): {[r + 1 for r in found_rows]}")
    else:
        print("В массиве нет строк, содержащих число 10.")

def task_18_func(arr):
    """Задание 3 (Функция №18): Поменять местами первую и последнюю строку"""
    print("\n--- Выполнение функции №18 ---")
    if arr.shape[0] < 2:
        print("В массиве меньше двух строк, обмен невозможен.")
        return

    arr_copy = arr.copy()
    arr_copy[[0, -1], :] = arr_copy[[-1, 0], :]
    print("Массив после замены первой и последней строки:")
    print(arr_copy)

def task_20_func(arr):
    """Задание 4 (Функция №20): Найти строку с наибольшей суммой элементов"""
    print("\n--- Выполнение функции №20 ---")
    row_sums = [np.sum(row) for row in arr]
    max_sum_idx = int(np.argmax(row_sums))

    print(f"Суммы строк: {row_sums}")
    print(f"Строка с наибольшей суммой (индекс {max_sum_idx}, номер {max_sum_idx + 1}):")
    print(arr[max_sum_idx])
    print(f"Значение наибольшей суммы: {row_sums[max_sum_idx]}")

def task_26_func(arr):
    """Задание 5 (Функция №26): Минимальный элемент среди максимальных элементов строк"""
    print("\n--- Выполнение функции №26 ---")
    max_in_rows = [np.max(row) for row in arr]
    min_of_max = min(max_in_rows)

    # Находим точные координаты элемента
    coords = []
    for i, row in enumerate(arr):
        for j, val in enumerate(row):
            if val == min_of_max:
                coords.append((i, j))

    print(f"Максимальные элементы по строкам: {max_in_rows}")
    print(f"Минимальный среди них: {min_of_max}")
    print(f"Его позиция (строка, столбец) [индексы с 0]: {coords}")

# Общий диспетчер меню функций (Пункт 4)
def execute_functions(arr):
    if arr is None:
        print("\nМассив не создан! Сначала создайте массив (пункт 2).")
        return

    while True:
        print("\n--- Меню выполнения функций (Вариант 4) ---")
        print("a. 1. Произведение ниже главной диагонали)")
        print("b. 2. Строки с числом 10)")
        print("c. 3. Поменять местами 1-ю и последнюю строку)")
        print("d. 4. Строка с наибольшей суммой)")
        print("e. 5. Мин. среди макс. элементов строк)")
        print("f. Назад в главное меню")

        sub_choice = input("Выберите пункт функции (a-f): ").strip().lower()

        if sub_choice == 'a':
            task_10_func(arr)
        elif sub_choice == 'b':
            task_16_func(arr)
        elif sub_choice == 'c':
            task_18_func(arr)
        elif sub_choice == 'd':
            task_20_func(arr)
        elif sub_choice == 'e':
            task_26_func(arr)
        elif sub_choice == 'f':
            break
        else:
            print("Неверный выбор. Введите букву от a до f.")

def main():
    rows, cols = None, None
    arr = None

    while True:
        print("\n================ Главное меню ================")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == '1':
            r, c = input_size()
            if r is not None and c is not None:
                rows, cols = r, c
                print(f"Размер успешно установлен: {rows}x{cols}")
        elif choice == '2':
            if rows is None or cols is None:
                print("Сначала укажите размер массива (пункт 1).")
            else:
                arr = create_array(rows, cols)
        elif choice == '3':
            view_array(arr)
        elif choice == '4':
            execute_functions(arr)
        elif choice == '5':
            print("Выход из программы. До свидания!")
            break
        else:
            print("Неверный выбор. Пожалуйста, введите число от 1 до 5.")

if __name__ == "__main__":
    main()# Старт проекта
# Функция ввода размера
# Функция создания массива
# Функция просмотра массива
# Функция 10
# Функция 16
# Функция 18
# Функция 20
# Функция 26
# Меню выхода
