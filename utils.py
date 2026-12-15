import json
from typing import Any, Dict, Optional

def load_data_from_json(file_path: str) -> Optional[Dict[str, Any]]:
    """Loads data from a json file with error handling."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Data loading error: {e}")
        return None

def save_data_to_json(data: Any, file_path: str) -> bool:
    """Serializes data to a json file."""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, sort_keys=True)
            return True
    except (IOError, TypeError) as e:
        print(f"Data saving error: {e}")
        return False

def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """Flattens nested dictionaries into a single level."""
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)