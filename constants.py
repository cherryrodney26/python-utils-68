"""
Application-wide constants and configuration limits for python-utils-68.
"""

from typing import Final, Dict, List

DEFAULT_TIMEOUT: Final[int] = 30
MAX_RETRIES: Final[int] = 3
BUFFER_SIZE: Final[int] = 4096
SUPPORTED_ENCODINGS: Final[List[str]] = ["utf-8", "ascii", "latin-1"]
DEFAULT_CONFIG: Final[Dict[str, str]] = {
    "mode": "production",
    "log_level": "INFO",
}


def get_default_timeout() -> int:
    """
    Retrieve the default timeout value.

    Returns:
        int: The default timeout in seconds.
    """
    return DEFAULT_TIMEOUT


def is_supported_encoding(encoding: str) -> bool:
    """
    Check if the provided encoding is supported.

    Args:
        encoding (str): The encoding name to check.

    Returns:
        bool: True if supported, False otherwise.
    """
    return encoding.lower() in SUPPORTED_ENCODINGS
