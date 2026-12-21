
"""Тесты декораторов и настройки логирования."""

from statistics_calculator.decorators import (
    count_calls,
    execution_time,
    log_calls,
    get_call_count,
)
from statistics_calculator.logger import setup_logging


def test_count_calls():
    """Проверяет подсчёт вызовов функции."""

    @count_calls
    def example():
        return "test"

    assert example() == "test"
    assert example() == "test"
    assert get_call_count(example) == 2


def test_log_calls(caplog):
    """Проверяет запись информации о вызове функции."""

    caplog.set_level("INFO", logger="statistics_calculator")

    @log_calls
    def example():
        return 10

    result = example()

    assert result == 10
    assert "example" in caplog.text


def test_execution_time():
    """Проверяет работу декоратора измерения времени."""

    @execution_time
    def example():
        return 5

    assert example() == 5


def test_decorators_preserve_function_name():
    """Проверяет сохранение имени функции."""

    @log_calls
    def example_function():
        return True

    assert example_function.__name__ == "example_function"


def test_setup_logging(tmp_path):
    """Проверяет настройку логирования в файл и консоль."""

    log_file = tmp_path / "test.log"

    logger = setup_logging(log_file)

    assert logger.name == "statistics_calculator"
    assert logger.level == 10
    assert len(logger.handlers) == 2

    logger.info("Тестовое сообщение")

    for handler in logger.handlers:
        handler.flush()

    assert log_file.exists()
    assert "Тестовое сообщение" in log_file.read_text(
        encoding="utf-8"
    )


def test_setup_logging_verbose(tmp_path):
    """Проверяет подробный режим логирования."""

    log_file = tmp_path / "verbose.log"

    logger = setup_logging(log_file, verbose=True)

    console_handler = logger.handlers[0]

    assert console_handler.level == 10
    assert logger.level == 10
