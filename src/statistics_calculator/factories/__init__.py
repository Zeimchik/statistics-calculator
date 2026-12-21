"""Фабрики функций для обработки данных."""

from .filters import (
    create_outlier_filter,
    create_normalizer,
    create_range_filter,
    create_pipeline,
)

__all__ = [
    "create_outlier_filter",
    "create_normalizer",
    "create_range_filter",
    "create_pipeline",
]