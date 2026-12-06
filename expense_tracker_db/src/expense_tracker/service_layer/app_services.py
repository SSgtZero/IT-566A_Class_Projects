"""Implements the application service layer."""

from typing import List

from expense_tracker.application_base import ApplicationBase
from expense_tracker.infrastructure_layer.expense import Expense
from expense_tracker.persistence_layer.file_persistence import FilePersistence
from expense_tracker.persistence_layer.mysql_persistence_wrapper \
    import MySQLPersistenceWrapper


class AppServices(ApplicationBase):
    """AppServices Class Definition"""

    def __init__(self, config: dict) -> None:
        """Initialize object."""
        super().__init__(self.__class__.__name__, config)
        self.expenses: List[Expense] = []
        self.FILES = FilePersistence(config)
        self.DB = MySQLPersistenceWrapper(config)

    def add_expense(self, expense: Expense) -> None:
        """Add an expense to the list."""
        self.expenses.append(expense)

    def get_all_expenses(self) -> List[Expense]:
        """Return all expenses sorted by date."""
        self.expenses.sort(key=lambda e: e.date)
        return self.expenses

    def filter_expenses(self, start_date: str = '', end_date: str = '',
                        category: str = '') -> List[Expense]:
        """Return the expenses that match every filter that is not blank."""
        results = []
        for expense in self.get_all_expenses():
            if start_date and expense.date < start_date:
                continue
            if end_date and expense.date > end_date:
                continue
            if category and expense.category.lower() != category.lower():
                continue
            results.append(expense)
        return results

    def get_category_totals(self) -> dict:
        """Return a dictionary of category name -> total amount."""
        totals = {}
        for e in self.expenses:
            category = e.category.title()
            totals[category] = totals.get(category, 0) + e.amount
        return totals
    
    def delete_expense(self, number: int) -> Expense:
        """Delete an expense by its number in the date-sorted list."""
        return self.get_all_expenses().pop(number - 1)

    def save_to_file(self, filename: str) -> str:
        """Save expenses to a JSON file and return its path."""
        file_path = self.FILES.get_file_path(filename, '.json')
        self.FILES.save_json(self.expenses, file_path)
        return file_path

    def open_from_file(self, filename: str) -> str:
        """Load expenses from a JSON file and return its path."""
        file_path = self.FILES.get_file_path(filename, '.json')
        self.expenses = self.FILES.open_json(file_path)
        return file_path

    def export_to_csv(self, expenses: List[Expense], filename: str) -> str:
        """Export expenses to a CSV file and return its path."""
        file_path = self.FILES.get_file_path(filename, '.csv')
        self.FILES.export_csv(expenses, file_path)
        return file_path

    def save_to_database(self) -> int:
        """Save expenses to the database and return how many were saved."""
        return self.DB.save_all_expenses(self.expenses)

    def load_from_database(self) -> int:
        """Load expenses from the database and return how many were loaded."""
        self.expenses = self.DB.select_all_expenses()
        return len(self.expenses)        