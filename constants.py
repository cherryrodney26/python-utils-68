import sys
from typing import Final, Dict, Any

# Using slots for memory efficiency in high-frequency objects
# Pre-calculating frequently accessed system constants

SYSTEM_PLATFORM: Final[str] = sys.platform
IS_WIN: Final[bool] = SYSTEM_PLATFORM == 'win32'
IS_LINUX: Final[bool] = SYSTEM_PLATFORM.startswith('linux')

# Cached mapping for status codes to minimize dictionary lookups
STATUS_MAP: Final[Dict[int, str]] = {
    200: 'OK',
    201: 'CREATED',
    400: 'BAD_REQUEST',
    401: 'UNAUTHORIZED',
    403: 'FORBIDDEN',
    404: 'NOT_FOUND',
    500: 'INTERNAL_SERVER_ERROR'
}

# Buffer sizes optimized for high-throughput I/O operations
BUFFER_SIZE_SMALL: Final[int] = 4096
BUFFER_SIZE_LARGE: Final[int] = 65536

class PerformanceConfig:
    __slots__ = ('_data',)
    
    def __init__(self, data: Dict[str, Any]):
        self._data = data

    def get_cached(self, key: str) -> Any:
        """O(1) access to configuration values."""
        return self._data.get(key)

# Global registry for system-wide configuration access
REGISTRY: Final[PerformanceConfig] = PerformanceConfig({
    'max_retries': 3,
    'timeout_seconds': 30,
    'enable_compression': True
})