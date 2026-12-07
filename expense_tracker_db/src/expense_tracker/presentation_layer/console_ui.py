"""Contains the definition for the ConsoleUI class."""

import sys
from datetime import datetime

from expense_tracker.application_base import ApplicationBase
from expense_tracker.infrastructure_layer.expense import Expense
from expense_tracker.service_layer.app_services import AppServices


class ConsoleUI(ApplicationBase):
    """Defines the ConsoleUI class."""

    def __init__(self, config: dict) -> None:
        """Initialize object."""
        super().__init__(self.__class__.__name__, config)
        self.app_services = AppServices(config)

    def display_menu(self) -> None:
        """Display the menu."""
        print(f"\n===== {self.META['app_name'].upper()} =====")
        print('1. Add expense')
        print('2. List all expenses')
        print('3. Filter expenses')
        print('4. Save expenses (file, database, or both)')
        print('5. Open expenses (file or database)')
        print('6. Export to CSV file')
        print('7. Category summary')
        print('8. Delete expense')
        print('9. Exit')

    def process_menu_choice(self) -> None:
        """Process the user's menu choice."""
        choice = input('Enter menu choice: ').strip()
        try:
            match choice:
                case '1': self.add_expense()
                case '2': self.list_expenses()
                case '3': self.filter_and_print_expenses()
                case '4': self.save_expenses()
                case '5': self.open_expenses()
                case '6': self.export_csv(self.app_services.expenses)
                case '7': self.print_category_summary()
                case '8': self.delete_expense()
                case '9': self.exit_app()
                case _: print(f'WARNING: {choice} is an invalid choice!')
        except Exception as e:
            self._logger.log_error(f'process_menu_choice: {e}')
            print(f'Problem: {e}')

    def start(self) -> None:
        """Display the menu and process choices until the user exits."""
        while True:
            self.display_menu()
            self.process_menu_choice()

    # Menu Item Methods

    def add_expense(self) -> None:
        """Prompt for an expense and add it."""
        expense = Expense()
        expense.date = self.prompt_for_date('Date (YYYY-MM-DD): ')
        expense.category = input('Category: ').strip()
        expense.description = input('Description: ').strip()
        expense.amount = self.prompt_for_amount('Amount: ')
        self.app_services.add_expense(expense)

    def list_expenses(self) -> None:
        """Print all expenses."""
        self.print_expenses(self.app_services.get_all_expenses())

    def filter_and_print_expenses(self) -> None:
        """Prompt for filters, print matches, and offer to export them."""
        print('Press Enter to skip a filter.')
        start_date = self.prompt_for_date('Start date: ', required=False)
        end_date = self.prompt_for_date('End date: ', required=False)
        category = input('Category: ').strip()
        results = self.app_services.filter_expenses(start_date, end_date, 
                                                    category)
        self.print_expenses(results)
        if results:
            answer = input('Export these results to CSV? (y/n): ')
            if answer.strip().lower() == 'y':
                self.export_csv(results)

    def save_expenses(self) -> None:
        """Save expenses to a JSON file, the database, or both."""
        print('Save to: 1. JSON file  2. Database  3. Both')
        choice = input('Choice: ').strip()
        if choice in ('1', '3'):
            filename = input('Filename to save: ').strip()
            file_path = self.app_services.save_to_file(filename)
            print(f'Saved to {file_path}')
        if choice in ('2', '3'):
            count = self.app_services.save_to_database()
            print(f'Saved {count} expense(s) to the database.')
        if choice not in ('1', '2', '3'):
            print('Nothing saved.')

    def open_expenses(self) -> None:
        """Load expenses from a JSON file or the database."""
        print('Open from: 1. JSON file  2. Database')
        choice = input('Choice: ').strip()
        if choice == '1': 
            filename = input('Filename to open: ').strip()
            file_path = self.app_services.open_from_file(filename)
            print(f'Opened {file_path}')
        elif choice == '2':
            count = self.app_services.load_from_database()
            print(f'Loaded {count} expense(s) from the database.')
        else:
            print('Nothing opened.')

    def export_csv(self, expenses: list) -> None:
        """Export the given expenses to a CSV file."""
        filename = input('CSV filename: ').strip()
        file_path = self.app_services.export_to_csv(expenses, filename)
        print(f'Exported to {file_path}')

    def print_expenses(self, expenses: list) -> None:
        """Print expenses followed by the total."""
        for expense in expenses:
            print(expense)
        total = sum(e.amount for e in expenses)
        print(f'{len(expenses)} expense(s)  Total: ${total:.2f}')

    def print_category_summary(self) -> None:
        """Print the total amount spent in each category."""
        totals = self.app_services.get_category_totals()
        for category in sorted(totals):
            print(f'{category: <15} ${totals[category]:>9.2f}')

    def delete_expense(self) -> None:
        """Show numbered expenses and delete the one the user picks."""
        expenses = self.app_services.get_all_expenses()
        for number, e in enumerate(expenses, start=1):
            print(f'{number}. {e}')
        try:
            number = int(input('Number to delete (Enter to cancel): '))
        except ValueError:
            number = 0
        if 1 <= number <= len(expenses):
            removed = self.app_services.delete_expense(number)
            print(f'Deleted {removed.date} {removed.category}')
        else:
            print('Nothing deleted.')

    def exit_app(self) -> None:
        """Offer to save, then exit."""
        answer = input('Save before exiting? (y/n): ')
        if answer.strip().lower() == 'y':
            self.save_expenses()
        sys.exit()

    # Input Helper Methods

    def prompt_for_date(self, prompt: str, required: bool = True) -> str:
        """Prompt until the user enters a valid YYYY-MM-DD date."""
        while True:
            text = input(prompt).strip()
            if not text and not required:
                return ''
            try:
                date = datetime.strptime(text, '%Y-%m-%d')
                return date.strftime('%Y-%m-%d')
            except ValueError:
                print('Invalid date. Use YYYY-MM-DD, for example 2026-11-25.')

    def prompt_for_amount(self, prompt: str) -> float:
        """Prompt until the user enters a number."""
        while True:
            try:
                return round(float(input(prompt)), 2)
            except ValueError:
                print('Invalid amount. Enter a number, for example 12.50')