"""
Data Processing Utilities

Helper functions for data transformation, date formatting, and calculations.
"""

from datetime import datetime
from typing import List, Dict
import pandas as pd


def format_month_name(date: datetime) -> str:
    """Convert datetime to abbreviated month name (Jan, Feb, etc.)"""
    return date.strftime("%b")


def calculate_percentages(values: Dict[str, float]) -> Dict[str, float]:
    """
    Calculate percentages from a dictionary of values
    
    Args:
        values: Dictionary of category -> amount
    
    Returns:
        Dictionary of category -> percentage (rounded to 1 decimal)
    """
    total = sum(values.values())
    if total == 0:
        return {k: 0.0 for k in values.keys()}
    
    return {k: round((v / total) * 100, 1) for k, v in values.items()}


def filter_by_date_range(df: pd.DataFrame, date_column: str, days: int) -> pd.DataFrame:
    """
    Filter DataFrame rows within a date range
    
    Args:
        df: DataFrame to filter
        date_column: Name of the date column
        days: Number of days from today to include
    
    Returns:
        Filtered DataFrame
    """
    today = datetime.now().date()
    end_date = (today + pd.Timedelta(days=days))
    
    df[date_column] = pd.to_datetime(df[date_column])
    mask = (df[date_column].dt.date >= today) & (df[date_column].dt.date <= end_date)
    
    return df[mask]
