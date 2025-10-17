# validators.py
from django.core.exceptions import ValidationError

def validate_username_length(username):
    """
    Validate that the username is at least 4 characters long.

    Example
    -------
    >>> validate_username_length("mike")
    None
    >>> validate_username_length("ab")
    Traceback (most recent call last):
        ...
    ValidationError: Username must be at least 4 characters long.
    """
    if len(username) < 4:
        raise ValidationError("Username must be at least 4 characters long.")
