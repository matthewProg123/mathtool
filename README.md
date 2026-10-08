# mathtool — лабораторная работа № 2

Продолжение лабораторной работы № 1. Проект переработан без изменения `main.py` из первой работы.

## Структура

```text
mathtool/
├── main.py
├── mathtool.py
├── cli.py
├── calc/
│   ├── __init__.py
│   ├── equation.py
│   ├── stats.py
│   ├── series.py
│   └── integration.py
├── numbers.txt
├── tests.txt
├── EXPLANATION.md
└── .gitignore
```

## Запуск в VS Code

Открыть папку проекта, открыть Terminal → New Terminal и выполнять команды из корня проекта.

```powershell
python mathtool.py --help
python mathtool.py solve -a 1 -b -3 -c 2
python mathtool.py stats --input numbers.txt
python mathtool.py series --func sqplus --terms 6
python mathtool.py series --func sqplus --eps 0.0001
python mathtool.py integrate --func ratio --from 0 --to 20 --steps 1000
```

## Проверка кода

```powershell
python -m compileall -q .
```

Полный набор тестов находится в `tests.txt`.

## Важный момент по `main.py`

Файл `main.py` оставлен ровно в том виде, в котором он был предоставлен для предыдущей лабораторной работы. ЛР №2 использует `mathtool.py` как точку входа приложения, поэтому `main.py` не участвует в работе новой команды и не заменяется.
