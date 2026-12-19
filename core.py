import functools
import itertools
from typing import Iterable, List, Any, Callable, Iterator

class CoreProcessor:
    """Performance-optimized processor for large datasets."""
    __slots__ = ('batch_size', '_cache_limit')

    def __init__(self, batch_size: int = 250):
        self.batch_size = batch_size
        self._cache_limit = 1024

    @functools.lru_cache(maxsize=1024)
    def transform_item(self, item: Any) -> Any:
        """Cached transformation to avoid redundant CPU cycles."""
        # Simulates a standard transformation that benefits from memoization
        return f"processed_{hash(item)}"

    def get_batches(self, stream: Iterable[Any]) -> Iterator[List[Any]]:
        """Generates memory-efficient batches from a data stream."""
        iterator = iter(stream)
        while True:
            batch = list(itertools.islice(iterator, self.batch_size))
            if not batch:
                break
            # Map transformation over the batch efficiently
            yield [self.transform_item(x) for x in batch]

    def filter_efficient(self, items: List[Any], criteria: Callable) -> List[Any]:
        """Optimized filtering using list comprehensions for speed."""
        return [i for i in items if criteria(i)]

def merge_streams(*streams: Iterable[Any]) -> Iterator[Any]:
    """Efficiently merges multiple streams using itertools without loading into memory."""
    return itertools.chain.from_iterable(streams)

def unique_ordered(iterable: Iterable[Any]) -> Iterator[Any]:
    """Yield unique elements, preserving order, with O(1) lookup optimization."""
    seen = set()
    for element in iterable:
        if element not in seen:
            seen.add(element)
            yield element