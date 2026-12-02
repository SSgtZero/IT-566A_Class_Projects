"""Implements behavior common to all application classes."""

from abc import ABC

from expense_tracker.logging_service import LoggingService


class ApplicationBase(ABC):
    """Give every subclass the configuration and a logger."""

    def __init__(self, subclass_name: str, config: dict) -> None:
        """Initialize instance."""
        self.config_dict = config
        self.META = config['meta']
        self._logger = LoggingService(subclass_name, config)