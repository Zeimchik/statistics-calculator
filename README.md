# Statistics Calculator

Консольное приложение на Python для обработки числовых наборов данных, фильтрации выбросов, нормализации и вычисления статистических показателей.

## Возможности

- Загрузка числовых данных из TXT- и JSON-файлов.
- Вычисление среднего арифметического и медианы.
- Вычисление дисперсии и стандартного отклонения.
- Определение минимального и максимального значений.
- Фильтрация выбросов.
- Фильтрация значений по заданному диапазону.
- Нормализация данных методами Min-Max и Z-score.
- Последовательная обработка данных с помощью конвейера.
- Логирование работы приложения.
- Измерение времени выполнения функций и подсчёт их вызовов.

## Структура проекта

```text
statistics-calculator/
├── data/
│   └── values.txt
├── src/
│   └── statistics_calculator/
│       ├── analyzers/
│       ├── decorators/
│       ├── factories/
│       ├── pipeline/
│       ├── __init__.py
│       └── logger.py
├── tests/
│   ├── test_dataset.py
│   ├── test_decorators.py
│   ├── test_factories.py
│   └── test_pipeline.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Установка

```bash
git clone https://github.com/Zeimchik/statistics-calculator.git
cd statistics-calculator
pip install -r requirements.txt
```

## Формат входных данных

Приложение принимает числовые данные в TXT- или JSON-файлах.

Пример содержимого TXT-файла:

```text
12.5
15.3
14.8
100.0
13.9
14.2
15.1
13.5
```

Каждое число записывается с новой строки.

## Запуск приложения

Общий формат команды:

```bash
PYTHONPATH=src python main.py --input INPUT --output OUTPUT --mode MODE
```

### Примеры команд

Показать справку:

```bash
PYTHONPATH=src python main.py --help
```

Показать версию:

```bash
PYTHONPATH=src python main.py --version
```

Обработать данные:

```bash
PYTHONPATH=src python main.py --input data/values.txt --output data/output.json --mode process
```

Вычислить статистические показатели:

```bash
PYTHONPATH=src python main.py --input data/values.txt --output data/stats.json --mode stats
```

Выполнить анализ:

```bash
PYTHONPATH=src python main.py --input data/values.txt --output data/analysis.json --mode analyze
```

Дополнительные параметры:

```bash
PYTHONPATH=src python main.py --input data/values.txt --output data/filtered.json --mode process --threshold 2 --normalization zscore --min-value 12 --max-value 20 --verbose
```

## Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| `--input` | Путь к входному файлу |
| `--output` | Путь для сохранения результата |
| `--mode` | Режим: `process`, `analyze` или `stats` |
| `--verbose` | Подробное логирование |
| `--min-value` | Минимальная граница диапазона |
| `--max-value` | Максимальная граница диапазона |
| `--threshold` | Порог фильтрации выбросов |
| `--normalization` | Метод нормализации: `minmax` или `zscore` |
| `--version` | Вывод версии приложения |

## Тестирование

Запуск всех тестов:

```bash
PYTHONPATH=src python -m pytest -v
```

Запуск тестов с измерением покрытия:

```bash
PYTHONPATH=src python -m coverage run --source=src/statistics_calculator -m pytest
```

Просмотр отчёта:

```bash
python -m coverage report -m
```

Создание HTML-отчёта:

```bash
python -m coverage html
```

HTML-отчёт будет находиться в каталоге `htmlcov/`.

## Профилирование

Профилирование с помощью cProfile:

```bash
PYTHONPATH=src python -m cProfile -s cumulative main.py --input data/values.txt --output data/profile-output.json --mode process
```

Измерение времени вычисления статистики с помощью timeit:

```bash
PYTHONPATH=src python -m timeit -s "from statistics_calculator.analyzers.dataset import Dataset; data = Dataset.from_file('data/values.txt')" "data()"
```

```bash
PYTHONPATH=src python -m timeit -s "from statistics_calculator.analyzers.dataset import Dataset" "Dataset.from_file('data/values.txt')"
```

## Логирование

Для журналирования используется стандартный модуль `logging`.

- В обычном режиме в консоль выводятся сообщения уровня INFO и выше.
- При использовании `--verbose` включается вывод DEBUG.
- В файл `data/app.log` записываются сообщения уровня DEBUG и выше.

## Используемые технологии

- Python 3
- argparse
- pathlib
- logging
- statistics
- pytest
- coverage
- cProfile
- timeit

## Автор

Парчук Илья Олеговичк ИТ-1-2026.
