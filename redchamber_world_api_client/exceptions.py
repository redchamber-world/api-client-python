"""The exceptions of the RedChamber World API client for Python"""

from typing import Any, Dict, List, Optional


class RedChamberError(Exception):
    """A request the API refused, or an answer that is not what this version of the library
    expects: every error the client raises is this, or one of its three kinds below.
    ``message`` is the API's own sentence, ``status_code`` the answer's status and ``code`` the
    API's error code when it names one. ``retry_after`` is the number of seconds the answer's
    ``Retry-After`` header says to wait — None when it has none — and ``body`` the answer's
    JSON body as data — None when it has none: every fact the API sends with a refusal is
    in it."""

    def __init__(
        self,
        message: str,
        status_code: int,
        code: Optional[str] = None,
        retry_after: Optional[int] = None,
        body: Any = None,
    ):
        self.message = message
        self.status_code = status_code
        self.code = code
        self.retry_after = retry_after
        self.body = body
        super().__init__(message)


class AuthenticationError(RedChamberError):
    """The API key is missing, invalid or expired (401)"""


class RateLimitError(RedChamberError):
    """Too many requests (429)"""


class ValidationError(RedChamberError):
    """The API could not read the request (422). ``errors`` lists each fault: the ``field`` it
    is about (None when the API names none) and its ``message``."""

    def __init__(
        self,
        message: str,
        status_code: int,
        code: Optional[str] = None,
        retry_after: Optional[int] = None,
        body: Any = None,
        errors: Optional[List[Dict[str, Optional[str]]]] = None,
    ):
        super().__init__(message, status_code, code, retry_after, body)
        self.errors = errors or []
