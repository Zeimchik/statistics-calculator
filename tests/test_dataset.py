import json
import pytest

from statistics_calculator import Dataset


def test_dataset_creation():
    dataset = Dataset([1, 2, 3])
    assert len(dataset) == 3


def test_dataset_from_txt(tmp_path):
    file_path = tmp_path / "values.txt"
    file_path.write_text("1.5\n2.5\n3.5", encoding="utf-8")

    dataset = Dataset.from_file(file_path)

    assert dataset[0] == 1.5
    assert dataset[2] == 3.5


def test_dataset_from_json(tmp_path):
    file_path = tmp_path / "values.json"
    file_path.write_text(
        json.dumps([1, 2, 3]),
        encoding="utf-8"
    )

    dataset = Dataset.from_file(file_path)

    assert len(dataset) == 3
    assert dataset[1] == 2.0


def test_dataset_from_string():
    dataset = Dataset.from_string("1.5 2.5 3.5")

    assert len(dataset) == 3
    assert dataset[0] == 1.5


def test_dataset_statistics():
    dataset = Dataset([1, 2, 3, 4, 5])

    assert dataset.calculate_mean() == 3
    assert dataset.calculate_median() == 3
    assert dataset.calculate_variance() == 2
    assert dataset.calculate_std_dev() == pytest.approx(1.41421356)
    assert dataset.calculate_min() == 1
    assert dataset.calculate_max() == 5
    assert dataset.calculate_range() == 4


def test_dataset_magic_methods():
    dataset = Dataset([10, 20, 30])

    assert len(dataset) == 3
    assert dataset[0] == 10
    assert dataset[1:] == [20.0, 30.0]
    assert "Dataset" in str(dataset)
    assert dataset()["count"] == 3


def test_dataset_invalid_values():
    with pytest.raises(TypeError):
        Dataset(["1", "2", "3"])

    with pytest.raises(TypeError):
        Dataset([True, 2, 3])

    with pytest.raises(ValueError):
        Dataset([1, float("inf")])


def test_dataset_empty_statistics():
    dataset = Dataset([])

    with pytest.raises(ValueError):
        dataset.calculate_mean()


def test_dataset_missing_file():
    with pytest.raises(FileNotFoundError):
        Dataset.from_file("missing_file.txt")


def test_dataset_invalid_string():
    with pytest.raises(ValueError):
        Dataset.from_string("1 2 abc")