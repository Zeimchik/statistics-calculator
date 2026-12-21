"""Конвейер обработки и анализа числовых данных."""

from statistics_calculator.analyzers.dataset import Dataset
from statistics_calculator.decorators import log_calls, execution_time
from statistics_calculator.factories import (
    create_outlier_filter,
    create_normalizer,
)


@log_calls
@execution_time
def process_dataset(
    dataset: Dataset,
    outlier_threshold: float = 1.5,
    normalization: str = "minmax",
) -> dict:
    """Удаляет выбросы, нормализует данные и вычисляет статистику."""

    if not isinstance(dataset, Dataset):
        raise TypeError("Ожидается объект Dataset.")

    values = dataset._values

    outlier_filter = create_outlier_filter(outlier_threshold)
    filtered_values = outlier_filter(values)

    if not filtered_values:
        raise ValueError("После удаления выбросов не осталось данных.")

    normalizer = create_normalizer(normalization)
    normalized_values = normalizer(filtered_values)

    result_dataset = Dataset(normalized_values)

    return {
        "original_count": len(dataset),
        "filtered_count": len(filtered_values),
        "removed_count": len(dataset) - len(filtered_values),
        "normalization": normalization,
        "statistics": result_dataset(),
        "processed_values": normalized_values,
    }