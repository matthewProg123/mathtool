# Тут описаны команды и параметры, которые можно писать в консоли
"""Разбор аргументов командной строки mathtool."""

import argparse

from calc.arrays import MAX_VALUE, MIN_VALUE
from calc.integration import FUNCTIONS
from calc.series import FORMULAS
from calc.sorting import METHODS


def build_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="Консольное приложение для математических расчётов.",
        allow_abbrev=False,
    )

    subparsers = parser.add_subparsers(dest="command")

    solve_parser = subparsers.add_parser(
        "solve",
        help="решение уравнения A*x^2 + B*x + C = 0",
        allow_abbrev=False,
    )
    solve_parser.add_argument("-a", type=int, default=None, help="коэффициент A")
    solve_parser.add_argument("-b", type=int, default=None, help="коэффициент B")
    solve_parser.add_argument("-c", type=int, default=None, help="коэффициент C")

    stats_parser = subparsers.add_parser(
        "stats",
        help="статистика числовой последовательности",
        allow_abbrev=False,
    )
    stats_parser.add_argument(
        "--input",
        help="файл с числами; без параметра читается стандартный ввод",
    )

    series_parser = subparsers.add_parser(
        "series",
        help="сумма знакочередующегося ряда",
        allow_abbrev=False,
    )
    series_parser.add_argument("--func", choices=sorted(FORMULAS), required=True)
    series_group = series_parser.add_mutually_exclusive_group(required=True)
    series_group.add_argument("--terms", type=int, help="количество слагаемых")
    series_group.add_argument("--eps", type=float, help="точность по последнему слагаемому")

    integrate_parser = subparsers.add_parser(
        "integrate",
        help="численное интегрирование",
        allow_abbrev=False,
    )
    integrate_parser.add_argument("--func", choices=sorted(FUNCTIONS), required=True)
    integrate_parser.add_argument("--from", dest="start", type=float, required=True)
    integrate_parser.add_argument("--to", dest="end", type=float, required=True)
    integrate_parser.add_argument("--steps", type=int, required=True)

    fill_parser = subparsers.add_parser(
        "fill",
        help="генерация массива случайных целых чисел",
        allow_abbrev=False,
    )
    fill_parser.add_argument(
        "-c", "--count", type=int, required=True,
        help="количество элементов, от 1 до 1000000",
    )
    fill_parser.add_argument(
        "--min", type=int, default=MIN_VALUE,
        help="нижняя граница значений (по умолчанию -100)",
    )
    fill_parser.add_argument(
        "--max", type=int, default=MAX_VALUE,
        help="верхняя граница значений (по умолчанию 100)",
    )
    fill_parser.add_argument(
        "--seed", type=int, default=None,
        help="начальное значение генератора для воспроизводимости",
    )
    fill_parser.add_argument(
        "-o", "--output",
        help="файл для записи массива; без параметра вывод на экран",
    )

    sort_parser = subparsers.add_parser(
        "sort",
        help="сортировка массива целых чисел",
        allow_abbrev=False,
    )
    sort_parser.add_argument(
        "-m", "--method", choices=sorted(METHODS), required=True,
        help="метод сортировки",
    )
    sort_parser.add_argument(
        "--order", choices=["asc", "desc"], default="asc",
        help="asc — по возрастанию, desc — по убыванию",
    )
    sort_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом; без параметра ввод с клавиатуры",
    )
    sort_parser.add_argument(
        "-o", "--output",
        help="файл для записи результата; без параметра вывод на экран",
    )

    search_parser = subparsers.add_parser(
        "search",
        help="двоичный поиск в массиве, упорядоченном по возрастанию",
        allow_abbrev=False,
    )
    search_parser.add_argument(
        "-v", "--value", type=int, required=True,
        help="искомое целое число, модуль не больше 1000",
    )
    search_parser.add_argument(
        "-i", "--input",
        help="файл с упорядоченным массивом; без параметра ввод с клавиатуры",
    )

    select_parser = subparsers.add_parser(
        "select",
        help="k-я порядковая статистика массива без полной сортировки",
        allow_abbrev=False,
    )
    select_parser.add_argument(
        "-k", "--rank", type=int, required=True,
        help="номер статистики, от 1 до длины массива",
    )
    select_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом; без параметра ввод с клавиатуры",
    )
    select_parser.add_argument(
        "--seed", type=int, default=None,
        help="начальное значение генератора для воспроизводимости",
    )

    shuffle_parser = subparsers.add_parser(
        "shuffle",
        help="перемешивание массива (Фишер–Йетс)",
        allow_abbrev=False,
    )
    shuffle_parser.add_argument(
        "-i", "--input",
        help="файл с исходным массивом; без параметра ввод с клавиатуры",
    )
    shuffle_parser.add_argument(
        "--seed", type=int, default=None,
        help="начальное значение генератора для воспроизводимости",
    )
    shuffle_parser.add_argument(
        "-o", "--output",
        help="файл для записи результата; без параметра вывод на экран",
    )

    return parser
