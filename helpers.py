import logging

def validate_payload(data):
    """Ensures input data conforms to expected schema."""
    if not isinstance(data, dict):
        raise ValueError("payload must be a dictionary")
    
    required_fields = {'id', 'payload_type', 'value'}
    if not all(field in data for field in required_fields):
        raise KeyError(f"missing required fields: {required_fields - data.keys()}")
    
    if not isinstance(data.get('id'), int):
        raise TypeError("id field must be an integer")
    
    return True

def process_main_loop(items):
    """Core loop with input validation wrapper."""
    logger = logging.getLogger(__name__)
    results = []

    for item in items:
        try:
            if validate_payload(item):
                # Simulate processing logic
                processed = item['value'] * 2
                results.append(processed)
        except (ValueError, KeyError, TypeError) as e:
            logger.error(f"Skipping invalid entry {item}: {e}")
            continue
            
    return results