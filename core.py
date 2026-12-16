import time
from functools import lru_cache
from typing import Callable, Any

class OptimizedProcessor:
    """Core processing engine with memoization and performance tracking."""

    def __init__(self, cache_size: int = 128) -> None:
        self.cache_size = cache_size
        self._execution_stats = {}

    def memoize_operation(self, func: Callable[..., Any]) -> Callable[..., Any]:
        """Wraps a function with LRU caching for performance optimization."""
        cached_func = lru_cache(maxsize=self.cache_size)(func)
        
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            start_time = time.perf_counter()
            try:
                result = cached_func(*args, **kwargs)
                return result
            finally:
                duration = time.perf_counter() - start_time
                func_name = func.__name__
                self._execution_stats[func_name] = self._execution_stats.get(func_name, 0.0) + duration

        return wrapper

    def get_stats(self) -> dict[str, float]:
        """Returns accumulated execution time statistics for monitored operations."""
        return self._execution_stats

    def clear_stats(self) -> None:
        """Resets all execution time metrics."""
        self._execution_stats.clear()


def fast_batch_process(items: list[Any], transform: Callable[[Any], Any]) -> list[Any]:
    """Optimized batch processor utilizing list comprehensions for speed."""
    return [transform(item) for item in items]