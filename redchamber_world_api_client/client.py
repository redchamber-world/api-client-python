"""The client class of the RedChamber World API client for Python."""

import requests
from datetime import date, datetime
from pydantic import BaseModel
from typing import Any, Dict, List, Optional, Type, TypeVar
from uuid import UUID
from .exceptions import AuthenticationError, RateLimitError, RedChamberError, ValidationError

from .api.worlds import WorldsAPI
from .api.assets import AssetsAPI
from .api.store import StoreAPI
from .api.projects import ProjectsAPI

#: what the library's error says of an answer that is not of the type a method declares for it
UNEXPECTED_ANSWER = "The API's answer is not what this version of the library expects"

#: a model of the library: what a method that declares one returns
Answered = TypeVar("Answered", bound=BaseModel)


class RedChamberClient:
    """
    RedChamber World API Client

    Example:
        client = RedChamberClient(api_key=os.environ["REDCHAMBER_API_KEY"])
        result = client.worlds.list_worlds()
    """

    DEFAULT_BASE_URL = "https://api.redchamber.world"

    def __init__(
        self,
        api_key: str,
        base_url: Optional[str] = None,
        timeout: int = 30,
    ):
        """
        Initialize the client.

        Args:
            api_key: Your API key from the developer portal
            base_url: Optional custom API base URL
            timeout: Request timeout in seconds
        """
        self.api_key = api_key
        self.base_url = (base_url or self.DEFAULT_BASE_URL).rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "X-API-Key": api_key,
            "Content-Type": "application/json",
            "User-Agent": "redchamber-python/1.2.0",
        })

        # Initialize API modules
        self.worlds = WorldsAPI(self)
        self.assets = AssetsAPI(self)
        self.store = StoreAPI(self)
        self.projects = ProjectsAPI(self)

    def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
    ) -> requests.Response:
        """Make an API request: the answer, or the error of a request the API refused"""
        url = f"{self.base_url}{path}"
        if params is not None:
            params = {name: self._text(value) for name, value in params.items()}

        response = self.session.request(
            method=method,
            url=url,
            params=params,
            json=json,
            timeout=self.timeout,
        )

        if not response.ok:
            raise self._refusal(response)

        return response

    @staticmethod
    def _text(value: Any) -> Any:
        """A value of an argument as the request carries it: a date or a time in ISO 8601, a
        UUID as its text; any other value as it is"""
        if isinstance(value, (date, datetime)):
            return value.isoformat()
        if isinstance(value, UUID):
            return str(value)
        return value

    @staticmethod
    def _body(response: requests.Response) -> Any:
        """An answer's JSON body as data — None when it has no body or its body is not JSON"""
        try:
            return response.json()
        except ValueError:
            return None

    def _unexpected(self, response: requests.Response) -> RedChamberError:
        """The error of an answer that is not what a method declares for it"""
        return RedChamberError(
            UNEXPECTED_ANSWER, response.status_code, body=self._body(response)
        )

    def _data(self, response: requests.Response) -> Any:
        """The data of an answer the library declares no type for, as it arrived: JSON data when
        the answer says it is JSON, its bytes when it says another type, None when it has no
        body"""
        if not response.content:
            return None
        if "json" not in response.headers.get("Content-Type", "").lower():
            return response.content
        try:
            return response.json()
        except ValueError as unreadable:
            raise self._unexpected(response) from unreadable

    def _model(self, response: requests.Response, model: Type[Answered]) -> Answered:
        """The answer as the library's ``model`` of it. An answer that does not fit the model
        raises the library's own error, with what did not fit as its cause"""
        try:
            return model.model_validate(response.json())
        except ValueError as unfit:
            raise self._unexpected(response) from unfit

    def _models(self, response: requests.Response, model: Type[Answered]) -> List[Answered]:
        """The answer as a list of the library's ``model``. An answer that is no list, or holds
        a member that does not fit the model, raises the library's own error, with what did not
        fit as its cause"""
        try:
            listed = response.json()
            if not isinstance(listed, list):
                raise ValueError("the answer is not a list")
            return [model.model_validate(member) for member in listed]
        except ValueError as unfit:
            raise self._unexpected(response) from unfit

    def _refusal(self, response: requests.Response) -> RedChamberError:
        """The error of an answer the API refused. Its message is the answer's own sentence
        ("message", else "detail" when that is a sentence), else the status alone; its code
        is the answer's "error" when it names one. It carries the seconds of the answer's
        "Retry-After" header when that is a number, and the answer's JSON body."""
        status = response.status_code
        body = self._body(response)
        said = body if isinstance(body, dict) else {}

        message = said.get("message")
        if not isinstance(message, str) or not message:
            message = said.get("detail")
        if not isinstance(message, str) or not message:
            message = f"HTTP {status}"
        code = said.get("error") if isinstance(said.get("error"), str) else None
        seconds = response.headers.get("Retry-After", "")
        retry_after = int(seconds) if seconds.isdigit() else None

        if status == 401:
            return AuthenticationError(message, status, code, retry_after, body)

        if status == 429:
            return RateLimitError(message, status, code, retry_after, body)

        if status == 422:
            listed = said.get("errors")
            errors = [
                {
                    "field": fault["field"] if isinstance(fault.get("field"), str) else None,
                    "message": fault["message"] if isinstance(fault.get("message"), str) else "",
                }
                for fault in (listed if isinstance(listed, list) else [])
                if isinstance(fault, dict)
            ]
            named = "; ".join(
                f"{fault['field']}: {fault['message']}" if fault["field"] else fault["message"]
                for fault in errors
            )
            if named:
                message = f"{message}: {named}"
            return ValidationError(message, status, code, retry_after, body, errors=errors)

        return RedChamberError(message, status, code, retry_after, body)
