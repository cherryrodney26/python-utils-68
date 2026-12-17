import re
from typing import Any, Union

def is_valid_email(email: str) -> bool:
    """
    Check if the provided string is a valid email address.

    Args:
        email: The string to validate.

    Returns:
        True if the email format is valid, False otherwise.
    """
    if not isinstance(email, str):
        return False
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return bool(re.match(pattern, email))

def is_valid_url(url: str) -> bool:
    """
    Verify if a string is a properly formatted HTTP/HTTPS URL.

    Args:
        url: The string to check.

    Returns:
        True for valid URLs starting with http or https.
    """
    if not isinstance(url, str):
        return False
    # Basic regex for standard URL structures
    pattern = r'^https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+'
    return bool(re.match(pattern, url))

def is_positive_integer(value: Any) -> bool:
    """
    Determine if the input is a positive integer.

    Args:
        value: Any input value to test.

    Returns:
        True if the value is an integer greater than zero.
    """
    return isinstance(value, int) and value > 0

def validate_range(value: Union[int, float], min_val: float, max_val: float) -> bool:
    """
    Check if a numeric value falls within a specific range inclusive.

    Args:
        value: The number to validate.
        min_val: The inclusive lower bound.
        max_val: The inclusive upper bound.

    Returns:
        True if the value is within bounds, False otherwise.
    """
    try:
        num_val = float(value)
        return float(min_val) <= num_val <= float(max_val)
    except (ValueError, TypeError):
        return False
