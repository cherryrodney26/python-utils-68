import json
import os
from typing import Any, Dict

def load_config(filepath: str, defaults: Dict[str, Any]) -> Dict[str, Any]:
    """
    Loads JSON configuration from disk with fallback to defaults.
    """
    config = defaults.copy()
    
    if os.path.exists(filepath):
        try:
            with open(filepath, 'r') as f:
                user_config = json.load(f)
                config.update(user_config)
        except (json.JSONDecodeError, IOError) as e:
            print(f"Configuration error: {e}. Using defaults.")
            
    return config

def get_env_config(key: str, default: Any = None) -> Any:
    """
    Retrieves environment variable with type-safe casting support.
    """
    value = os.getenv(key)
    if value is None:
        return default
    
    if isinstance(default, bool):
        return value.lower() in ('true', '1', 'yes')
    if isinstance(default, int):
        return int(value)
        
    return value