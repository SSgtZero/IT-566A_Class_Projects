"""Defines the MYSQLPersistenceWrapper class."""

from typing import List

from mysql import connector
from mysql.connector.pooling import MySQLConnectionPool

from expense_tracker.application_base import ApplicationBase
from expense_tracker.infrastructure_layer.expense import Expense


class MySQLPersistenceWrapper(ApplicationBase):
    """Saved and load expenses using the MySQL database."""

    def __init__(self, config: dict) -> None:
        """Initialize object."""
        super().__init__(self.__class__.__name__, config)
        self.DATABASE = config['database']
        self._connection_pool = self._initialize_database_connection_pool()

        # SQL Query Constants
        self.SELECT_ALL_EXPENSES = \
            "SELECT expense_date, name, description, amount " \
            "FROM expenses, categories " \
            "WHERE (`categories`.id = category_id) " \
            "ORDER BY expense_date"

        self.DELETE_ALL_EXPENSES = "DELETE FROM expenses"

        self.INSERT_CATEGORY = \
            "INSERT IGNORE INTO categories (name) VALUES (%s)"

        self.INSERT_EXPENSE = \
            "INSERT INTO expenses " \
            "(expense_date, category_id, description, amount) " \
            "SELECT %s, id, %s, %s FROM categories WHERE name = %s"

    def select_all_expenses(self) -> List[Expense]:
        """Return a list of Expense objects from the database."""
        try:
            connection = self._get_connection()
            with connection:
                cursor = connection.cursor()
                with cursor:
                    cursor.execute(self.SELECT_ALL_EXPENSES)
                    results = cursor.fetchall()
            return [Expense(str(row[0]), row[1], row[2], float(row[3]))
                    for row in results]
        except Exception as e:
            self._logger.log_error(f'select_all_expenses: {e}')
            raise

    def save_all_expenses(self, expenses: List[Expense]) -> int:
        """Replace all expenses in the database with the given list."""
        try:
            connection = self._get_connection()
            with connection:
                cursor = connection.cursor()
                with cursor:
                    cursor.execute(self.DELETE_ALL_EXPENSES)
                    for e in expenses:
                        cursor.execute(self.INSERT_CATEGORY, [e.category])
                        cursor.execute(self.INSERT_EXPENSE,
                                       [e.date, e.description, e.amount,
                                        e.category])
                    connection.commit()
            self._logger.log_debug(f'Saved {len(expenses)} expenses.')
            return len(expenses)
        except Exception as e:
            self._logger.log_error(f'save_all_expenses: {e}')
            raise

    ##### Private Utility Methods #####

    def _initialize_database_connection_pool(self) -> MySQLConnectionPool:
        """Create the database connection pool, or return None on failure."""
        pool = self.DATABASE['pool']
        try:
            self._logger.log_debug('Creating connection pool...')
            return MySQLConnectionPool(
                pool_name=pool['name'],
                pool_size=pool['size'],
                pool_reset_session=pool['reset_session'],
                use_pure=pool['use_pure'],
                **self.DATABASE['connection']['config'])
        except connector.Error as err:
            self._logger.log_error(f'Problem creating connection pool: {err}')
            return None

    def _get_connection(self):
        """Return a connection from the pool, connecting first if needed."""
        if self._connection_pool is None:
            self._connection_pool = self._initialize_database_connection_pool()
        if self._connection_pool is None:
            raise ConnectionError('Cannot connect to the database. '
                                  'Is MySQL running in MAMP?')
        return self._connection_pool.get_connection()