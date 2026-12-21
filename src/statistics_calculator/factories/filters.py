"""Фабрики функций для обработки числовых данных."""

from statistics import mean, pstdev


def create_outlier_filter(threshold: float):
    """Создаёт фильтр выбросов на основе стандартного отклонения."""
    if isinstance(threshold, bool) or not isinstance(threshold, (int, float)):
        raise TypeError("Порог должен быть числом.")

    if threshold <= 0:
        raise ValueError("Порог должен быть больше нуля.")

    def outlier_filter(values: list[float]) -> list[float]:
        if not values:
            return []

        average = mean(values)
        deviation = pstdev(values)

        if deviation == 0:
            return list(values)

        return [
            value
            for value in values
            if abs(value - average) <= threshold * deviation
        ]

    return outlier_filter


def create_normalizer(method: str):
    """Создаёт функцию нормализации данных."""
    if method not in ("minmax", "zscore"):
        raise ValueError(
            "Метод должен быть 'minmax' или 'zscore'."
        )

    def normalizer(values: list[float]) -> list[float]:
        if not values:
            return []

        if method == "minmax":
            minimum = min(values)
            maximum = max(values)

            if maximum == minimum:
                return [0.0 for _ in values]

            return [
                (value - minimum) / (maximum - minimum)
                for value in values
            ]

        average = mean(values)
        deviation = pstdev(values)

        if deviation == 0:
            return [0.0 for _ in values]

        return [
            (value - average) / deviation
            for value in values
        ]

    return normalizer


def create_range_filter(min_v: float, max_v: float):
    """Создаёт фильтр значений в заданном диапазоне."""
    if min_v > max_v:
        raise ValueError(
            "Минимальная граница не может быть больше максимальной."
        )

    def range_filter(values: list[float]) -> list[float]:
        return [
            value
            for value in values
            if min_v <= value <= max_v
        ]

    return range_filter


def create_pipeline(transforms: list):
    """Создаёт конвейер последовательного преобразования данных."""
    if not isinstance(transforms, (list, tuple)):
        raise TypeError("Преобразования должны быть списком или кортежем.")

    for transform in transforms:
        if not callable(transform):
            raise TypeError("Каждое преобразование должно быть функцией.")

    def pipeline(values: list[float]) -> list[float]:
        result = list(values)

        for transform in transforms:
            result = transform(result)

        return result

    return pipeline