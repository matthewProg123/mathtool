# Поиск k-й порядковой статистики без полной сортировки (quickselect, разбиение Ломуто)
"""Порядковая статистика: разбиение Ломуто и поиск значения на месте k."""

import random


def partition(values, left, right, rng):
    """Разбить values[left..right] вокруг случайного опорного. Вернуть его итоговый индекс."""
    q = rng.randint(left, right)
    values[q], values[right] = values[right], values[q]
    pivot = values[right]
    i = left
    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1
    values[i], values[right] = values[right], values[i]
    return i


def statistic(values, k, seed=None):
    """Вернуть k-ю порядковую статистику (k с 1). Список при этом переставляется."""
    if not values:
        raise ValueError("ОШИБКА: массив пуст")
    if not isinstance(k, int) or isinstance(k, bool):
        raise ValueError("ОШИБКА: номер статистики должен быть целым числом")
    if k < 1 or k > len(values):
        raise ValueError(f"ОШИБКА: номер статистики вне диапазона 1..{len(values)}")

    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        if target < p:
            right = p - 1
        else:
            left = p + 1
    return values[left]
