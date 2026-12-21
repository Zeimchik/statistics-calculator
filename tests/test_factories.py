import pytest

from statistics_calculator.factories import (
    create_outlier_filter,
    create_normalizer,
    create_range_filter,
    create_pipeline,
)


def test_outlier_filter():
    filter_func = create_outlier_filter(1.5)
    result = filter_func([12.5, 15.3, 14.8, 100.0, 13.9, 14.2, 15.1, 13.5])

    assert 100.0 not in result
    assert len(result) == 7


def test_outlier_filter_empty():
    filter_func = create_outlier_filter(2)
    assert filter_func([]) == []


def test_outlier_filter_invalid_threshold():
    with pytest.raises(ValueError):
        create_outlier_filter(0)

    with pytest.raises(ValueError):
        create_outlier_filter(-1)

    with pytest.raises(TypeError):
        create_outlier_filter("2")


def test_minmax_normalizer():
    normalize = create_normalizer("minmax")

    assert normalize([1, 2, 3, 4, 5]) == [
        0.0, 0.25, 0.5, 0.75, 1.0
    ]


def test_zscore_normalizer():
    normalize = create_normalizer("zscore")
    result = normalize([1, 2, 3])

    assert sum(result) == pytest.approx(0)
    assert result[0] == pytest.approx(-1.22474487)
    assert result[2] == pytest.approx(1.22474487)


def test_normalizer_invalid_method():
    with pytest.raises(ValueError):
        create_normalizer("unknown")


def test_normalizer_empty_and_constant():
    normalize = create_normalizer("minmax")

    assert normalize([]) == []
    assert normalize([5, 5, 5]) == [0.0, 0.0, 0.0]


def test_range_filter():
    filter_func = create_range_filter(2, 4)

    assert filter_func([1, 2, 3, 4, 5]) == [2, 3, 4]


def test_range_filter_invalid_bounds():
    with pytest.raises(ValueError):
        create_range_filter(5, 2)


def test_pipeline():
    range_filter = create_range_filter(2, 4)
    normalize = create_normalizer("minmax")
    pipeline = create_pipeline([range_filter, normalize])

    assert pipeline([1, 2, 3, 4, 5]) == [0.0, 0.5, 1.0]


def test_pipeline_invalid_transform():
    with pytest.raises(TypeError):
        create_pipeline([1, 2, 3])


def test_pipeline_empty():
    pipeline = create_pipeline([])
    assert pipeline([1, 2, 3]) == [1, 2, 3]