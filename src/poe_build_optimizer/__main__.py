"""Main entry point for PoE Build Optimizer."""

from .api_client import APIClient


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
