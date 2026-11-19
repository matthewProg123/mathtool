# Четыре сортировки: пузырьком, выбором, вставками и подсчётом
"""Сортировки целых массивов в обоих направлениях и таблица методов."""

from calc.arrays import MIN_VALUE, MAX_VALUE


def _is_out_of_order(a, b, descending):
    """Истина, если пара (a, b) стоит не по порядку и её надо поменять местами."""
    if descending:
        return a < b
    return a > b


def bubble(values, descending=False):
    """Сортировка пузырьком с ранним выходом, если обменов не было."""
    n = len(values)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if _is_out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break


def selection(values, descending=False):
    """Сортировка выбором: на i-е место встаёт лучший из оставшихся элементов."""
    n = len(values)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if _is_out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]


def insertion(values, descending=False):
    """Сортировка вставками: каждый элемент вставляется в упорядоченную часть."""
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        while j > 0 and _is_out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current


def counting(values,min = MIN_VALUE ,max = MAX_VALUE, descending=False):
    """Сортировка подсчётом: возможна, потому что значения лежат в MIN_VALUE..MAX_VALUE."""
    
    size = max - min + 1
    counters = [0] * size
    for value in values:
        try:
            counters[value - min] += 1
        except IndexError:
            return 
    k = 0
    indices = range(size)
    if descending:
        indices = reversed(range(size))
    for index in indices:
        for _ in range(counters[index]):
            values[k] = index + min
            k += 1


METHODS = {}
METHODS["bubble"] = bubble
METHODS["selection"] = selection
METHODS["insertion"] = insertion
METHODS["counting"] = counting
