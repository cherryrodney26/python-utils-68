import json
from typing import Any, Dict, Optional

def clean_data(data: Any, default: Any = None) -> Any:
    """Recursively sanitizes input data to ensure dictionary structure."""
    if isinstance(data, dict):
        return {str(k): clean_data(v) for k, v in data.items()}
    if isinstance(data, list):
        return [clean_data(i) for i in data]
    return data if data is not None else default

def load_json_file(file_path: str) -> Dict[str, Any]:
    """Safe loading and parsing of json configuration files."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return clean_data(data) if isinstance(data, dict) else {}
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """Flatten nested dictionary keys into a single level."""
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)