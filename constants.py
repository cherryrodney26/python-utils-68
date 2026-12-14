from typing import Final, Dict, Any

# Application configuration constants
VERSION: Final[str] = "1.0.0"
DEFAULT_TIMEOUT: Final[int] = 30
MAX_RETRIES: Final[int] = 3

# Environment mapping for core services
ENV_CONFIG: Dict[str, Any] = {
    "development": {"debug": True, "log_level": "DEBUG"},
    "production": {"debug": False, "log_level": "INFO"}
}

def get_timeout_value(multiplier: int = 1) -> int:
    """Calculate operational timeout based on multiplier.

    Args:
        multiplier: Integer factor to scale default timeout.

    Returns:
        int: The calculated timeout duration in seconds.
    """
    return DEFAULT_TIMEOUT * multiplier

def get_environment_settings(env: str = "development") -> Dict[str, Any]:
    """Retrieve configuration settings for a given environment.

    Args:
        env: Target environment name.

    Returns:
        Dict[str, Any]: Configuration dictionary for the environment.

    Raises:
        KeyError: If the requested environment is not defined.
    """
    return ENV_CONFIG[env]