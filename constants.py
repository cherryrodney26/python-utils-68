import os

DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3
BUFFER_SIZE = 1024
SUPPORTED_ENCODINGS = ('utf-8', 'ascii', 'latin-1')

class ConfigurationError(Exception):
    pass

def get_env_constant(name: str, default: any = None) -> any:
    try:
        value = os.getenv(name)
        if value is None:
            if default is None:
                raise ConfigurationError(f'Environment variable {name} not found and no default provided.')
            return default
            
        if isinstance(default, int):
            return int(value)
        elif isinstance(default, float):
            return float(value)
        elif isinstance(default, bool):
            return value.lower() in ('true', '1', 'yes', 'on')
            
        return value
    except ValueError as e:
        raise ConfigurationError(f'Invalid type conversion for environment variable {name}: {e}') from e
    except Exception as e:
        if isinstance(e, ConfigurationError):
            raise
        raise ConfigurationError(f'Unexpected error retrieving constant {name}: {e}') from e

TIMEOUT = get_env_constant('PYTHON_UTILS_TIMEOUT', DEFAULT_TIMEOUT)
RETRIES = get_env_constant('PYTHON_UTILS_RETRIES', MAX_RETRIES)
