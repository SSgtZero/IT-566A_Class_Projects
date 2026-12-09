from context import Expense


def test_to_dict():
    e = Expense('2026-12-09', 'Food', 'Mangoes', 2.50)
    assert e.to_dict()['category'] == 'Food'