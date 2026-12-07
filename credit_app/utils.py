"""Formatting helpers for the fictional credit demo."""
import langchain


def format_amount(cents):
    return f"{cents / 100:.2f}"
