"""API client for fetching PoE.ninja data."""

import json
import requests


class APIClient:
    """Client for interacting with PoE.ninja API."""

    BASE_URL = "https://poe.ninja/poe1/api/data"
    DEFAULT_TIMEOUT = 10

    def __init__(self, timeout: int = DEFAULT_TIMEOUT):
        """
        Initialize the API client.

        Args:
            timeout: Request timeout in seconds
        """
        self.timeout = timeout
        self.session = requests.Session()

    def get_index_state(self) -> dict:
        """
        Fetch the current index state from PoE.ninja.

        Returns:
            Dictionary containing index state data

        Raises:
            requests.RequestException: If the request fails
            json.JSONDecodeError: If response is not valid JSON
        """
        try:
            endpoint = f"{self.BASE_URL}/index-state"
            response = self.session.get(endpoint, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise requests.RequestException(f"Error fetching index state: {e}")
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(
                f"Error parsing index state response: {e.msg}",
                e.doc,
                e.pos,
            )

    def get_index_state_string(self) -> str:
        """
        Fetch index state and return as formatted JSON string.

        Returns:
            Formatted JSON string

        Raises:
            requests.RequestException: If the request fails
            json.JSONDecodeError: If response is not valid JSON
        """
        index_state = self.get_index_state()
        return json.dumps(index_state, indent=2)

    def close(self) -> None:
        """Close the session."""
        self.session.close()

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
