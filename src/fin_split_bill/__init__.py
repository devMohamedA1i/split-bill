"""Expense splitting and debt simplification."""

from .core import settle_balances, split_amount, split_expense

__version__ = "0.1.0"
__all__ = ["settle_balances", "split_amount", "split_expense"]
