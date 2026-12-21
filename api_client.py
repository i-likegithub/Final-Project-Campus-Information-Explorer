import requests

API_URL = "https://jsonplaceholder.typicode.com/users"


class APIError(Exception):
    """Custom exception for API retrieval problems."""
    pass


def fetch_users():
    """
    Retrieve user records from JSONPlaceholder.

    Returns:
        list: A list of user dictionaries.

    Raises:
        APIError: If the API request fails or returns invalid data.
    """

    try:
        response = requests.get(API_URL, timeout=10)

        # Check for HTTP errors
        response.raise_for_status()

        # Convert JSON response into Python data
        users = response.json()

        # Verify that the response is a list
        if not isinstance(users, list):
            raise APIError("The API returned an unexpected data format.")

        return users

    except requests.exceptions.RequestException as error:
        raise APIError(
            "Unable to connect to the API. "
            "Please check your internet connection and try again."
        ) from error

    except ValueError as error:
        raise APIError(
            "The API returned invalid JSON data."
        ) from error