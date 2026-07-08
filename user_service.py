import requests from typing import Dict, Any, Optional

class UserServiceError(Exception): 
    """Custom exception for user service errors."""
    pass

    def fetch_user_profile(user_id: int) -> Dict[str, Any]: 
        """Fetch a user profile from the external REST API.

        Parameters
        ----------
        user_id : int
            The unique identifier of the user.

        Returns
        -------
        Dict[str, Any]
            A dictionary containing the user's profile data.

        Raises
        ------
        UserServiceError
            If the user is not found (404) or if a network error occurs.
        """
        url = f"https://api.example.com/users/{user_id}"
        try:
            response = requests.get(url, timeout=5)
        except requests.exceptions.Timeout:
            raise UserServiceError(f"Request timed out for user {user_id}")
        except requests.exceptions.ConnectionError:
            raise UserServiceError(f"Network connection failed for user {user_id}")

        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            raise UserServiceError(f"User {user_id} not found")
        else:
            raise UserServiceError(
                f"Unexpected status code {response.status_code} for user {user_id}"
            )