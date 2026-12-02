"""Contains the definition for the Expense class."""

class Expense():
    """Implements an Expense entity."""

    def __init__(self, date: str = '', category: str = '',
                 description: str = '', amount: float = 0.0) -> None:
        """Initialize instance."""
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def to_dict(self) -> dict:
        """Return the expense as a dictionary for JSON and CSV files."""
        return {'date': self.date, 'category': self.category,
                'description': self.description, 'amount': self.amount}

    def __str__(self) -> str:
        """Return the expense as one line for the console."""
        return (f'{self.date} {self.category:<15} '
                f'{self.description:<25} ${self.amount:>9.2f}')