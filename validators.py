import re
from typing import Any, Optional

# Regular expressions for common validation patterns
EMAIL_REGEX = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
URL_REGEX = r"^https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+"

def is_valid_email(email: str) -> bool:
    """Verify if the string follows basic email format."""
    if not email or not isinstance(email, str):
        return False
    return bool(re.match(EMAIL_REGEX, email))

def is_valid_url(url: str) -> bool:
    """Verify if the string is a valid HTTP/HTTPS URL."""
    if not url or not isinstance(url, str):
        return False
    return bool(re.match(URL_REGEX, url))

def validate_numeric_range(value: Any, min_val: float, max_val: float) -> bool:
    """Check if the value is within an inclusive numeric range."""
    try:
        num_value = float(value)
        return min_val <= num_value <= max_val
    except (ValueError, TypeError):
        return False

def is_valid_integer(value: Any) -> bool:
    """Check if the input can be safely converted to an integer."""
    try:
        if isinstance(value, (int, float, str)):
            # Handle potential string-represented floats
            int(float(value))
            return True
        return False
    except (ValueError, TypeError, OverflowError):
        return False

def validate_length(text: str, min_len: int = 1, max_len: Optional[int] = None) -> bool:
    """Validate string length based on provided bounds."""
    if not isinstance(text, str):
        return False

    str_len = len(text)
    is_above_min = str_len >= min_len
    is_below_max = max_len is None or str_len <= max_len

    return is_above_min and is_below_max