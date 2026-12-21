"""Главный модуль калькулятора статистических показателей."""

import argparse
import json
import logging
import sys
from pathlib import Path

from statistics_calculator import Dataset, __version__
from statistics_calculator.logger import setup_logging
from statistics_calculator.pipeline import process_dataset


ROOT = Path(__file__).resolve().parent
DEFAULT_LOG_PATH = ROOT / "data" / "app.log"


def create_parser():
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Калькулятор статистических показателей."
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Путь к входному TXT или JSON-файлу.",
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Путь для сохранения результата.",
    )

    parser.add_argument(
        "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы.",
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Включить подробное логирование.",
    )

    parser.add_argument(
        "--min-value",
        type=float,
        help="Минимальное допустимое значение.",
    )

    parser.add_argument(
        "--max-value",
        type=float,
        help="Максимальное допустимое значение.",
    )

    parser.add_argument(
        "--threshold",
        type=float,
        default=1.5,
        help="Порог удаления выбросов.",
    )

    parser.add_argument(
        "--normalization",
        choices=["minmax", "zscore"],
        default="minmax",
        help="Метод нормализации.",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    return parser


def main():
    """Запускает приложение."""
    parser = create_parser()
    args = parser.parse_args()

    setup_logging(DEFAULT_LOG_PATH, args.verbose)
    logger = logging.getLogger("statistics_calculator")

    try:
        dataset = Dataset.from_file(args.input)

        if args.min_value is not None or args.max_value is not None:
            min_value = (
                args.min_value
                if args.min_value is not None
                else float("-inf")
            )
            max_value = (
                args.max_value
                if args.max_value is not None
                else float("inf")
            )

            if min_value > max_value:
                raise ValueError(
                    "Минимальное значение не может быть больше максимального."
                )

            values = [
                value
                for value in dataset._values
                if min_value <= value <= max_value
            ]
            dataset = Dataset(values)

        if args.mode == "process":
            result = process_dataset(
                dataset,
                outlier_threshold=args.threshold,
                normalization=args.normalization,
            )

        elif args.mode == "analyze":
            result = dataset()

        else:
            result = {
                "count": len(dataset),
                "mean": dataset.calculate_mean(),
                "median": dataset.calculate_median(),
                "variance": dataset.calculate_variance(),
                "std_dev": dataset.calculate_std_dev(),
                "min": dataset.calculate_min(),
                "max": dataset.calculate_max(),
                "range": dataset.calculate_range(),
            }

        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        output_path.write_text(
            json.dumps(result, ensure_ascii=False, indent=4),
            encoding="utf-8",
        )

        logger.info("Результат сохранён в %s", output_path)
        print(json.dumps(result, ensure_ascii=False, indent=4))

        return 0

    except FileNotFoundError as error:
        logger.error("%s", error)
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1

    except (ValueError, TypeError) as error:
        logger.error("%s", error)
        print(f"Ошибка: {error}", file=sys.stderr)
        return 2

    except OSError as error:
        logger.error("%s", error)
        print(f"Ошибка работы с файлом: {error}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())