# python-utils-68

![License](https://img.shields.io/badge/license-MIT-blue.svg)

A lightweight collection of optimized Python helper functions designed to streamline daily automation and data processing tasks. This toolkit eliminates boilerplate code by providing robust wrappers for complex file I/O, schema validation, and performance monitoring.

## Features

*   **Smart I/O:** Atomic file writing with automatic directory creation and native support for JSON, YAML, and CSV serialization.
*   **Performance Tracking:** High-precision decorators for measuring function execution time and peak memory consumption in production environments.
*   **Deep Mapping:** Recursive dictionary merging and nested key extraction using dot-notation path strings (e.g., `user.profile.id`).
*   **Validation Suite:** Type-safe input sanitization and regex-based validation for common data patterns like UUIDs and ISO timestamps.

## Installation

Install the package directly from PyPI:

```bash
pip install python-utils-68
```

Alternatively, for development environments, clone the repository and install in editable mode:

```bash
git clone https://github.com/Developer/python-utils-68.git
cd python-utils-68
pip install -e .
```

## Quick Start

The following example demonstrates how to use the dictionary utilities and the execution timer:

```python
from python_utils_68 import FileHandler, deep_get, log_runtime

# Sample nested configuration
config = {
    "system": {
        "database": {
            "port": 5432,
            "host": "localhost"
        }
    }
}

@log_runtime
def initialize_service():
    # Safely access nested keys without multiple KeyError checks
    db_port = deep_get(config, "system.database.port", default=8080)
    
    # Write configuration to a file with auto-created directories
    FileHandler.save_json("output/settings.json", config, indent=4)
    print(f"Service started on port: {db_port}")

if __name__ == "__main__":
    initialize_service()
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.