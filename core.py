import functools
import time
from typing import Callable, Any

# Cache implementation for frequent computation results
# Using lru_cache for O(1) retrieval of expensive operations

class PerformanceOptimizer:
    """Utility class to handle performance-related decorators."""

    @staticmethod
    def memoize(maxsize: int = 128) -> Callable:
        """Decorator to cache function results based on arguments."""
        return functools.lru_cache(maxsize=maxsize)

    @staticmethod
    def timing_monitor(func: Callable) -> Callable:
        """Decorator to log execution time for performance analysis."""
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            start = time.perf_counter()
            result = func(*args, **kwargs)
            duration = time.perf_counter() - start
            # Practical logging for performance monitoring
            print(f"DEBUG: {func.__name__} executed in {duration:.6f}s")
            return result
        return wrapper

def heavy_computation(data: int) -> int:
    """Example function needing performance optimization."""
    time.sleep(0.1)
    return data * data

# Optimized version using memoization
optimized_calc = PerformanceOptimizer.memoize(maxsize=1024)(heavy_computation)

def batch_process(items: list) -> list:
    """Efficient generator-based batch processing for large lists."""
    return [optimized_calc(i) for i in items]