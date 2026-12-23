# mathtool

Консольное приложение на Python. Лабораторные работы №1–5.

## Структура

- `mathtool.py` — точка входа приложения, обработчики команд.
- `cli.py` — параметры командной строки (argparse).
- `calc/equation.py` — решение квадратного уравнения.
- `calc/stats.py` — статистика числовой последовательности.
- `calc/series.py` — вычисление сумм рядов.
- `calc/integration.py` — численное интегрирование.
- `calc/arrays.py` — генерация, проверка, двоичный поиск и перемешивание массива.
- `calc/sorting.py` — семь алгоритмов сортировки.
- `calc/selection.py` — поиск k-й порядковой статистики без полной сортировки.
- `main.py` — отдельный замер времени сортировок.
- `tests/` — модульные тесты.
- `tests.txt` — результаты консольных проверок лабораторных работ №2–5.

## Запуск в VS Code

Откройте папку проекта и терминал (Terminal → New Terminal).
Команды выполняются из корня проекта. Для macOS используйте `python3`.

```bash
python3 mathtool.py --help
python3 mathtool.py solve -a 1 -b -3 -c 2
python3 mathtool.py stats --input numbers.txt
python3 mathtool.py series --func sqplus --terms 6
python3 mathtool.py series --func third --eps 0.00001
python3 mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
```

## ЛР №3–4. Массивы, поиск и сортировки

```bash
python3 mathtool.py fill -c 20 --min -10 --max 10 --seed 1 -o small.txt
python3 mathtool.py sort -m counting -i small.txt -o sorted.txt
python3 mathtool.py search -v 5 -i sorted.txt
python3 mathtool.py sort -m quick -i example.txt --order desc
python3 mathtool.py sort -m merge -i example.txt
python3 mathtool.py sort -m heap -i example.txt
```

Методы сортировки: bubble, selection, insertion, counting, quick, merge, heap.
Для двоичного поиска массив должен быть отсортирован по возрастанию.

## ЛР №5. Порядковая статистика и перемешивание

```bash
python3 mathtool.py select -k 4 -i selection.txt --seed 1
python3 mathtool.py shuffle -i selection.txt --seed 1 -o shuffled.txt
```

Команда `select` использует Quickselect с разбиением Ломуто. Параметр `-k` начинается с единицы. Команда `shuffle` использует алгоритм Фишера–Йетса. Параметр `--seed` позволяет воспроизводить результаты.

## Проверка

```bash
python3 -m unittest discover -s tests -v
python3 -m compileall -q .
```

В `tests.txt` приведены результаты проверок предыдущих работ и ЛР №5.
