"""Provides the LoggingService convenience class."""

import logging
import os


class LoggingService():
    """Write log messages to the console and/or a log file."""

    def __init__(self, class_name: str, config: dict) -> None:
        """Initialize instance."""
        settings = config['logging']
        self._logger = logging.getLogger(class_name)
        self._logger.propagate = False
        self._logger.setLevel(settings['log_level'].upper())

        if not self._logger.handlers:
            formatter = logging.Formatter(
                '%(levelname)s:%(name)s:%(asctime)s:%(message)s')
            if settings['log_to_console']:
                console_handler = logging.StreamHandler()
                console_handler.setFormatter(formatter)
                self._logger.addHandler(console_handler)
            if settings['log_to_file']:
                os.makedirs(settings['logs_dir'], exist_ok=True)
                log_name = (f"{config['meta']['log_prefix']}_"
                            f"{settings['log_filename']}")
                log_file = os.path.join(settings['logs_dir'], log_name)
                file_handler = logging.FileHandler(log_file)
                file_handler.setFormatter(formatter)
                self._logger.addHandler(file_handler)

    def log_debug(self, message: str) -> None:
        """Log to debug."""
        self._logger.debug(message)

    def log_error(self, message: str) -> None:
        """Log to error."""
        self._logger.error(message)