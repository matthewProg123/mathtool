# Генерация массивов, проверка данных и двоичный поиск для команд fill, sort, search
"""Массивы целых чисел: константы, генерация, проверки, двоичный поиск."""

import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def validate_count(count):
    """Проверить количество элементов: от 1 до MAX_COUNT включительно."""
    if count < 1 or count > MAX_COUNT:
        raise ValueError("ОШИБКА: количество элементов вне диапазона 1..1000000")


def validate_bounds(low, high):
    """Проверить границы генерации: в пределах MIN_VALUE..MAX_VALUE и low <= high."""
    if low < MIN_VALUE or low > MAX_VALUE:
        raise ValueError("ОШИБКА: нижняя граница вне допустимого диапазона -100..100")
    if high < MIN_VALUE or high > MAX_VALUE:
        raise ValueError("ОШИБКА: верхняя граница вне допустимого диапазона -100..100")
    if low > high:
        raise ValueError("ОШИБКА: нижняя граница больше верхней")


def validate_array(values):
    """Проверить прочитанный массив: количество и диапазон значений."""
    validate_count(len(values))
    for value in values:
        if value < MIN_VALUE or value > MAX_VALUE:
            raise ValueError("ОШИБКА: значение вне допустимого диапазона -100..100")


def validate_search_value(value):
    """Проверить искомое значение: модуль не больше MAX_SEARCH."""
    if abs(value) > MAX_SEARCH:
        raise ValueError("ОШИБКА: искомое значение вне допустимого диапазона -1000..1000")


def generate(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создать список из count случайных целых чисел от low до high включительно."""
    random.seed(seed)
    result = []
    for _ in range(count):
        result.append(random.randint(low, high))
    return result


def validate_order(values):
    """Проверить, что массив упорядочен по возрастанию (нужно для поиска)."""
    for index in range(len(values) - 1):
        if values[index] > values[index + 1]:
            raise ValueError("ОШИБКА: массив не упорядочен по возрастанию")


def binary_search(values, target):
    """Найти target в списке, упорядоченном по возрастанию. Индекс с нуля или None."""
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None


def shuffle(values, seed=None):
    """Перемешать список на месте по алгоритму Фишера–Йетса. Возвращает None."""
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]
