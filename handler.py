import logging

# Configure logging for the main processing loop
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def validate_input(data: dict) -> bool:
    """Ensures data integrity before processing."""
    required_keys = {'id', 'payload', 'timestamp'}
    if not all(k in data for k in required_keys):
        return False
    if not isinstance(data.get('id'), int):
        return False
    return True

def process_requests(request_queue: list):
    """
    Main processing loop for incoming requests.
    Validates input schemas before execution.
    """
    for request in request_queue:
        try:
            if not validate_input(request):
                logger.warning(f"Invalid input rejected: {request}")
                continue
            
            # Simulate processing logic
            result = request['payload']
            logger.info(f"Successfully processed ID {request['id']}: {result}")
            
        except Exception as e:
            logger.error(f"Unexpected failure during processing: {e}")

if __name__ == "__main__":
    # Example integration
    sample_data = [
        {"id": 1, "payload": "data_a", "timestamp": 1625097600},
        {"id": "invalid", "payload": "data_b"},
        {"id": 2, "payload": "data_c", "timestamp": 1625097700}
    ]
    process_requests(sample_data)