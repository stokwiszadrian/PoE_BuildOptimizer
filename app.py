"""
PoE Build Optimizer - Main entry point.

This is a wrapper for the refactored project structure.
See src/poe_build_optimizer/ for the main implementation.
"""

import sys
from pathlib import Path

# Add src directory to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from poe_build_optimizer import POBConverter, APIClient


def main():
    """Run the application."""
    print("Hello world!")

    try:
        with APIClient(timeout=10) as client:
            index_state_str = client.get_index_state_string()
            print(index_state_str)
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()