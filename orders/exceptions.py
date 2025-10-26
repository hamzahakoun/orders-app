from fastapi import status

class NotAuthenticatedError(Exception):
    """Raised when the user is not authenticated."""

    def __init__(self):
        super().__init__("Not authenticated (token is invalid or expired)", status.HTTP_401_UNAUTHORIZED)
  