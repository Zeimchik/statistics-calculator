
"""Настройка журналирования приложения."""

import logging
from pathlib import Path


def get_logger():
    """Возвращает логгер приложения."""
    return logging.getLogger("statistics_calculator")


def setup_logging(log_file: Path, verbose: bool = False):
    """Настраивает вывод логов в консоль и файл."""

    logger = get_logger()
    logger.setLevel(logging.DEBUG)

    # Удаляем старые обработчики, чтобы не дублировать сообщения.
    if logger.handlers:
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)
            handler.close()

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] %(message)s"
    )

    # Вывод в консоль.
    console_handler = logging.StreamHandler()
    console_handler.setLevel(
        logging.DEBUG if verbose else logging.INFO
    )
    console_handler.setFormatter(formatter)

    # Запись в файл.
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    file_handler = logging.FileHandler(
        log_path,
        encoding="utf-8",
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
