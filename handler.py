from typing import Callable, Any, Optional
import logging

logger = logging.getLogger(__name__)

class ProcessingError(Exception):
    """Custom exception raised for critical execution errors."""
    pass

def safe_execute(func: Callable[..., Any], *args: Any, fallback: Optional[Any] = None, **kwargs: Any) -> Any:
    """Execute a function with robust error handling for edge cases."""
    try:
        if not callable(func):
            raise TypeError("Provided target is not callable")
        return func(*args, **kwargs)
    except TypeError as te:
        logger.error(f"Type mismatch encountered: {te}")
        if fallback is not callable and fallback is not None:
            return fallback
        raise ProcessingError("Invalid arguments passed to function") from te
    except ValueError as ve:
        logger.warning(f"Value error during execution: {ve}")
        return fallback
    except ZeroDivisionError:
        logger.error("Mathematical division by zero detected")
        return fallback
    except Exception as exc:
        logger.critical(f"Unexpected critical failure: {exc}", exc_info=True)
        raise ProcessingError(f"Unhandled exception in {func.__name__}") from exc

def validate_and_process(data: Optional[dict], processor: Callable[[dict], Any]) -> Any:
    """Process input data with strict boundary validation."""
    if data is None:
        logger.warning("Received null data payload, returning empty result")
        return {}
    
    if not isinstance(data, dict):
        raise ProcessingError("Data payload must be a dictionary")
        
    return safe_execute(processor, data)