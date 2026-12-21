
"""Класс для хранения и анализа числовых наборов данных."""

import json
import math
from pathlib import Path
from statistics import mean, median, pvariance, pstdev
from typing import Union


class Dataset:
    """Хранит числовой набор данных и вычисляет статистические показатели."""

    def __init__(self, values: list[float]):
        """Создаёт набор данных и проверяет входные значения."""
        if not isinstance(values, (list, tuple)):
            raise TypeError("Данные должны быть списком или кортежем.")

        self._values = []

        for value in values:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError("Все элементы должны быть числами.")

            if not math.isfinite(value):
                raise ValueError("Числа должны быть конечными.")

            self._values.append(float(value))

    @classmethod
    def from_file(cls, path: Union[str, Path]) -> "Dataset":
        """Загружает набор данных из TXT или JSON."""
        file_path = Path(path)

        if not file_path.exists():
            raise FileNotFoundError(
                f"Файл не найден: {file_path}"
            )

        if not file_path.is_file():
            raise ValueError("Указанный путь не является файлом.")

        try:
            content = file_path.read_text(encoding="utf-8")

            if file_path.suffix.lower() == ".txt":
                values = [
                    float(line.strip())
                    for line in content.splitlines()
                    if line.strip()
                ]

            elif file_path.suffix.lower() == ".json":
                values = json.loads(content)

                if not isinstance(values, list):
                    raise ValueError(
                        "JSON должен содержать список чисел."
                    )

            else:
                raise ValueError(
                    "Поддерживаются только файлы TXT и JSON."
                )

            return cls(values)

        except json.JSONDecodeError as error:
            raise ValueError("Некорректный JSON-файл.") from error

    @classmethod
    def from_string(cls, text: str) -> "Dataset":
        """Создаёт набор данных из строки с числами."""
        if not isinstance(text, str):
            raise TypeError("Входные данные должны быть строкой.")

        try:
            values = [
                float(item)
                for item in text.replace(",", " ").split()
            ]
        except ValueError as error:
            raise ValueError(
                "Строка содержит некорректные числовые данные."
            ) from error

        return cls(values)

    def __len__(self) -> int:
        """Возвращает количество элементов."""
        return len(self._values)

    def __str__(self) -> str:
        """Возвращает текстовое представление набора."""
        return f"Dataset: {self._values}"

    def __call__(self) -> dict:
        """Возвращает все статистические показатели."""
        return {
            "count": len(self),
            "mean": self.calculate_mean(),
            "median": self.calculate_median(),
            "variance": self.calculate_variance(),
            "std_dev": self.calculate_std_dev(),
            "min": self.calculate_min(),
            "max": self.calculate_max(),
            "range": self.calculate_range(),
        }

    def __getitem__(self, index):
        """Позволяет получать элементы по индексу и срезу."""
        return self._values[index]

    def _check_empty(self):
        """Проверяет, что набор не пустой."""
        if not self._values:
            raise ValueError(
                "Невозможно вычислить статистику пустого набора."
            )

    def calculate_mean(self) -> float:
        """Вычисляет среднее арифметическое."""
        self._check_empty()
        return mean(self._values)

    def calculate_median(self) -> float:
        """Вычисляет медиану."""
        self._check_empty()
        return median(self._values)

    def calculate_variance(self) -> float:
        """Вычисляет генеральную дисперсию."""
        self._check_empty()
        return pvariance(self._values)

    def calculate_std_dev(self) -> float:
        """Вычисляет генеральное стандартное отклонение."""
        self._check_empty()
        return pstdev(self._values)

    def calculate_min(self) -> float:
        """Находит минимальное значение."""
        self._check_empty()
        return min(self._values)

    def calculate_max(self) -> float:
        """Находит максимальное значение."""
        self._check_empty()
        return max(self._values)

    def calculate_range(self) -> float:
        """Вычисляет размах набора данных."""
        self._check_empty()
        return self.calculate_max() - self.calculate_min()
