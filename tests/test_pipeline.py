import pytest

from statistics_calculator import Dataset
from statistics_calculator.pipeline import process_dataset


def test_process_dataset():
    dataset = Dataset([1, 2, 3, 4, 100])

    result = process_dataset(dataset)

    assert result["original_count"] == 5
    assert result["filtered_count"] == 4
    assert result["removed_count"] == 1
    assert result["normalization"] == "minmax"
    assert len(result["processed_values"]) == 4


def test_process_dataset_zscore():
    dataset = Dataset([1, 2, 3, 4, 5])

    result = process_dataset(
        dataset,
        outlier_threshold=3,
        normalization="zscore",
    )

    assert result["normalization"] == "zscore"
    assert result["statistics"]["count"] == 5


def test_process_dataset_invalid_dataset():
    with pytest.raises(TypeError):
        process_dataset([1, 2, 3])


def test_process_dataset_invalid_normalization():
    dataset = Dataset([1, 2, 3])

    with pytest.raises(ValueError):
        process_dataset(dataset, normalization="unknown")


def test_process_dataset_invalid_threshold():
    dataset = Dataset([1, 2, 3])

    with pytest.raises(ValueError):
        process_dataset(dataset, outlier_threshold=0)