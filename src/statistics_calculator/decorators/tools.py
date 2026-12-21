
"""Декораторы для логирования, подсчёта вызовов и измерения времени."""

from functools import wraps
from time import perf_counter

from statistics_calculator.logger import get_logger


_call_counts = {}


def log_calls(func):
    """Логирует вызов функции и её результат."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        logger = get_logger()
        logger.info("Вызов функции %s", func.__name__)

        result = func(*args, **kwargs)

        logger.info("Функция %s завершена", func.__name__)
        return result

    return wrapper


def count_calls(func):
    """Считает количество вызовов каждой функции."""

    _call_counts[func] = 0

    @wraps(func)
    def wrapper(*args, **kwargs):
        _call_counts[func] += 1
        wrapper.call_count = _call_counts[func]
        return func(*args, **kwargs)

    wrapper.call_count = 0
    wrapper._original_function = func
    return wrapper


def get_call_count(func):
    """Возвращает количество вызовов декорированной функции."""

    original = getattr(func, "_original_function", func)
    return _call_counts.get(original, 0)


def execution_time(func):
    """Измеряет время выполнения функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)
        elapsed = perf_counter() - start

        get_logger().debug(
            "Функция %s выполнялась %.6f сек.",
            func.__name__,
            elapsed,
        )
        return result

    return wrapper
