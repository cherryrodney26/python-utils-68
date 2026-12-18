import os
from typing import Any, Dict


class ConfigLoader:
    """Loads configuration from environment variables with fallback defaults."""

    def __init__(self, defaults: Dict[str, Any]) -> None:
        self._defaults = defaults
        self._config: Dict[str, Any] = {}
        self.load()

    def load(self) -> Dict[str, Any]:
        """Load configuration by merging defaults and environment overrides."""
        self._config = self._defaults.copy()
        
        for key, default_value in self._defaults.items():
            env_key = f"APP_{key.upper() }"
            if env_key in os.environ:
                raw_value = os.environ[env_key]
                self._config[key] = self._cast_value(raw_value, default_value)
                
        return self._config

    def _cast_value(self, value: str, default: Any) -> Any:
        """Cast string environment variable to match default value type."""
        if isinstance(default, bool):
            return value.lower() in ("true", "1", "yes", "on")
        if isinstance(default, int):
            try:
                return int(value)
            except ValueError:
                return default
        if isinstance(default, float):
            try:
                return float(value)
            except ValueError:
                return default
        return value

    def get(self, key: str, default: Any = None) -> Any:
        """Retrieve a configuration value by key."""
        return self._config.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self._config[key]
