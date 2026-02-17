# PoE Build Optimizer

A Python project for analyzing and optimizing Path of Exile character builds.

## Project Structure

```
PoE_BuildOptimizer/
├── src/poe_build_optimizer/       # Main package source code
│   ├── __init__.py               # Package initialization and exports
│   ├── __main__.py               # Entry point when running as module
│   ├── pob_converter.py          # PoB code/XML conversion (POBConverter class)
│   └── api_client.py             # API interaction (APIClient class)
├── tests/                         # Test directory (currently empty)
├── app.py                         # Main entry point script
├── testBuild.xml                 # Sample build XML file
└── README.md                      # This file
```

## Installation

### Requirements
- Python 3.9+
- lxml
- requests

### Setup

1. Create and activate a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Unix/Mac
```

2. Install dependencies:
```bash
pip install lxml requests
```

## Usage

Run the application:
```bash
python app.py
```

Or as a module:
```bash
python -m src.poe_build_optimizer
```

## Classes

### POBConverter
Handles encoding/decoding of Path of Building codes and XML operations.

**Methods:**
- `code_to_xml(code: str) -> str` - Convert PoB code to XML
- `xml_to_code(xml: str) -> str` - Convert XML to PoB code
- `save_xml_to_file(xml: str, filepath: str) -> None` - Write XML to file
- `load_xml_from_file(filepath: str) -> str` - Read XML from file

### APIClient
Client for PoE.ninja API interactions.

**Methods:**
- `get_index_state() -> dict` - Fetch current index state
- `get_index_state_string() -> str` - Get index state as formatted JSON

**Context Manager:**
```python
with APIClient() as client:
    data = client.get_index_state()
```

## Development

When adding new features, create classes in appropriate modules under `src/poe_build_optimizer/`.

Example structure for new features:
```python
# src/poe_build_optimizer/build_analyzer.py
class BuildAnalyzer:
    """Analyzes Path of Exile build statistics."""
    def __init__(self, xml: str):
        self.xml = xml
    
    def calculate_dps(self) -> float:
        # Implementation
        pass
```

Then import in `__init__.py`:
```python
from .build_analyzer import BuildAnalyzer

__all__ = ["BuildAnalyzer", ...]
```
