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


def counting(values, descending=False, min=MIN_VALUE, max=MAX_VALUE):
    """Сортировка подсчётом: возможна, потому что значения лежат в min..max."""
    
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


def _comes_before(a, b, descending):
    """Истина, если a должно стоять раньше b в отсортированном порядке."""
    # то же, что не _is_out_of_order(b, a): равные значения не стоят «раньше»
    return _is_out_of_order(b, a, descending)


def quick(values, descending=False):
    """Быстрая сортировка Хоара: разбиение вокруг опорного из середины."""
    _quick_sort(values, 0, len(values) - 1, descending)


def _quick_sort(values, left, right, descending):
    # большая часть обрабатывается в цикле, меньшая — рекурсивно:
    # тогда глубина стека O(log n) и большие массивы не падают с RecursionError
    while left < right:
        pivot = values[(left + right) // 2]  # опорное значение, не индекс
        i = left
        j = right
        while i <= j:
            while _comes_before(values[i], pivot, descending):
                i += 1
            while _comes_before(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1
        if j - left < right - i:
            _quick_sort(values, left, j, descending)
            left = i
        else:
            _quick_sort(values, i, right, descending)
            right = j


def merge(values, descending=False):
    """Сортировка слиянием: делим пополам, упорядочиваем части, сливаем."""
    _merge_sort(values, 0, len(values) - 1, descending)


def _merge_sort(values, left, right, descending):
    if left >= right:
        return
    middle = (left + right) // 2
    _merge_sort(values, left, middle, descending)
    _merge_sort(values, middle + 1, right, descending)
    _merge_parts(values, left, middle, right, descending)


def _merge_parts(values, left, middle, right, descending):
    merged = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        if _comes_before(values[j], values[i], descending):
            merged.append(values[j])
            j += 1
        else:
            merged.append(values[i])
            i += 1
    merged.extend(values[i:middle + 1])  # остаток левой части (может быть пустым)
    merged.extend(values[j:right + 1])   # остаток правой части (может быть пустым)
    values[left:right + 1] = merged


def _sift(values, index, size, descending):
    # size — число элементов рабочей части кучи, а не последний индекс
    while True:
        chosen = index
        for child in (2 * index + 1, 2 * index + 2):
            if child < size and _comes_before(values[chosen], values[child], descending):
                chosen = child
        if chosen == index:
            return
        values[index], values[chosen] = values[chosen], values[index]
        index = chosen


def heap(values, descending=False):
    """Пирамидальная сортировка: куча на том же списке, без временной памяти."""
    n = len(values)
    for index in range(n // 2 - 1, -1, -1):
        _sift(values, index, n, descending)
    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        _sift(values, 0, end, descending)


METHODS = {}
METHODS["bubble"] = bubble
METHODS["selection"] = selection
METHODS["insertion"] = insertion
METHODS["counting"] = counting
METHODS["quick"] = quick
METHODS["merge"] = merge
METHODS["heap"] = heap
