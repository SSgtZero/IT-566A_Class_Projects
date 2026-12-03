"""Define the FilePersistence class."""

import csv
import json
import os
from typing import List

from expense_tracker.application_base import ApplicationBase
from expense_tracker.infrastructure_layer.expense import Expense


class FilePersistence(ApplicationBase):
    """Save, open, and export expenses using files."""

    def __init__(self, config: dict) -> None:
        """Initialize object."""
        super().__init__(self.__class__.__name__, config)
        self.DATA_DIR = config['files']['data_dir']
        self.FIELDNAMES = ['date', 'category', 'description', 'amount']

    def get_file_path(self, filename: str, extension: str) -> str:
        """Return the path to filename in the data directory."""
        os.makedirs(self.DATA_DIR, exist_ok=True)
        if not filename.endswith(extension):
            filename = filename + extension
        return os.path.join(self.DATA_DIR, filename)

    def save_json(self, expenses: List[Expense], file_path: str) -> None:
        """Write expenses to a JSON file."""
        json_string = json.dumps(
            {'expenses': [e.to_dict() for e in expenses]}, indent=4)
        with open(file_path, 'w', encoding ='utf-8') as f:
            f.write(json_string)
        self._logger.log_debug(f'Saved {len(expenses)} to {file_path}')

    def open_json(self, file_path: str) -> List[Expense]:
        """Read expenses from a JSON file."""
        with open(file_path, 'r', encoding='utf-8') as f:
            json_string = f.read()
        items = json.loads(json_string)['expenses']
        return [Expense(**item) for item in items]

    def export_csv(self, expenses: List[Expense], file_path: str) -> None:
        """Write expenses to a CSV file that Excel can open."""
        with open(file_path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=self.FIELDNAMES)
            writer.writerheader()
            writer.writerows([e.to_dict() for e in expenses]) 