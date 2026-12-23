# Главный файл, его и запускаем. Тут выбирается команда и печатается результат
"""Точка входа консольного приложения mathtool."""

import sys
import time

from calc import arrays, equation, integration, selection, series, sorting, stats
from calc.sorting import METHODS
from cli import build_parser


def read_array(input_path):
    """Прочитать массив целых чисел из файла или с клавиатуры и проверить его."""
    if input_path:
        try:
            with open(input_path, encoding="utf-8-sig") as handle:
                text = handle.read()
        except OSError as error:
            raise ValueError("ОШИБКА: файл не открывается") from error
    else:
        print("Введите числа (конец — пустая строка или EOF):", file=sys.stderr)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip() == "":
                break
            lines.append(line)
        text = " ".join(lines)

    words = text.replace(",", " ").split()
    values = []
    for word in words:
        try:
            values.append(int(word))
        except ValueError as error:
            raise ValueError(f"ОШИБКА: {word} не является целым числом") from error

    arrays.validate_array(values)
    return values


def write_array(values, output_path):
    """Записать массив в файл одной строкой и сообщить число элементов."""
    text = " ".join(str(x) for x in values) + "\n"
    try:
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError as error:
        raise ValueError("ОШИБКА: файл не записывается") from error
    print(f"Записано элементов: {len(values)} в файл {output_path}")


def show_array(values, output_path):
    """Показать массив на экране одной строкой или записать его в файл."""
    if output_path:
        write_array(values, output_path)
    else:
        print(" ".join(str(x) for x in values))


def measure_time(label, operation, parameters):
    """Выполнить операцию, измерить время и сообщить его в поток ошибок."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {label}: {elapsed:.6f} с", file=sys.stderr)
    return result


def read_values(input_path):
    """Прочитать числа из файла или стандартного ввода."""
    values = []

    if input_path:
        try:
            with open(input_path, encoding="utf-8-sig") as handle:
                sources = handle
                _read_lines(values, sources)
        except OSError as error:
            raise ValueError("ОШИБКА: файл не открывается") from error
    else:
        # _read_lines(values, sys.stdin)
        while 1:
            a = input()
            if a == "":
                break
            for i in a.split():
                values.append(float(i))
            


    stats.validate_values(values)
    return values


def _read_lines(s, ttt):
    for line in ttt:
        if line.strip() == "":
            break
        for word in line.split():
            try:
                s.append(float(word))
            except ValueError as error:
                raise ValueError(f"ОШИБКА: {word} не является числом") from error


def process_solve(args):
    supplied = [args.a is not None, args.b is not None, args.c is not None]
    if any(supplied) and not all(supplied):
        raise ValueError("ОШИБКА: укажите все три коэффициента либо ни одного")

    if not any(supplied):
        a = int(input("Введите A: "))
        b = int(input("Введите B: "))
        c = int(input("Введите C: "))
    else:
        a, b, c = args.a, args.b, args.c

    equation.validate_coefficients(a, b, c)
    kind, discriminant, roots = equation.solve(a, b, c)

    if kind == "линейное":
        print("Уравнение линейное")
        print(f"x = {roots[0]:.3f}")
        return 0

    print("Уравнение квадратное")
    print(f"D = {discriminant}")

    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")

    return 0


def process_stats(args):
    values = read_values(args.input)

    for label, function, decimals in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        elif decimals == 0:
            print(f"{label}: {value}")
        else:
            print(f"{label}: {value:.{decimals}f}")

    return 0


def process_series(args):
    term_function, formula = series.FORMULAS[args.func]

    if args.terms is not None:
        term_count, result = series.sum_by_terms(term_function, args.terms)
    else:
        term_count, result = series.sum_by_eps(term_function, args.eps)

    print(formula)
    print(f"Слагаемых: {term_count}")
    print(f"Сумма ряда: {result:.4f}")
    return 0


def process_integrate(args):
    info = integration.FUNCTIONS[args.func]
    integration.validate_steps(args.steps)
    integration.validate_limits(args.start, args.end, info)

    result = integration.integrate(
        info["function"],
        args.start,
        args.end,
        args.steps,
    )

    print(info["formula"])
    print(f"Значение интеграла: {result:.4f}")
    return 0


def process_fill(args):
    """Обработчик команды fill: проверить параметры, создать и показать массив."""
    arrays.validate_count(args.count)
    arrays.validate_bounds(args.min, args.max)

    values = arrays.generate(args.count, args.min, args.max, args.seed)

    show_array(values, args.output)
    return 0


def process_sort(args):
    """Обработчик команды sort: прочитать, отсортировать выбранным методом, показать."""
    values = read_array(args.input)
    method = METHODS[args.method]
    descending = args.order == "desc"

    measure_time(f"sort ({args.method})", method, [values, descending])

    show_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def process_search(args):
    """Обработчик команды search: проверить порядок массива и найти значение."""
    arrays.validate_search_value(args.value)
    values = read_array(args.input)
    arrays.validate_order(values)

    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.")
        return 1

    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def process_select(args):
    """Обработчик команды select: найти k-ю порядковую статистику без сортировки."""
    values = read_array(args.input)

    result = measure_time(
        "select", selection.statistic, [values, args.rank, args.seed]
    )

    print(f"Значение порядковой статистики: {result}")
    return 0


def process_shuffle(args):
    """Обработчик команды shuffle: перемешать массив и показать или записать его."""
    values = read_array(args.input)

    measure_time("shuffle", arrays.shuffle, [values, args.seed])

    show_array(values, args.output)
    print("Массив перемешан.")
    return 0


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return 0

    try:
        if args.command == "solve":
            return process_solve(args)
        if args.command == "stats":
            return process_stats(args)
        if args.command == "series":
            return process_series(args)
        if args.command == "integrate":
            return process_integrate(args)
        if args.command == "fill":
            return process_fill(args)
        if args.command == "sort":
            return process_sort(args)
        if args.command == "search":
            return process_search(args)
        if args.command == "select":
            return process_select(args)
        if args.command == "shuffle":
            return process_shuffle(args)
    except (ValueError, EOFError) as error:
        print(str(error), file=sys.stderr)
        return 1

    print("ОШИБКА: неизвестная команда", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
