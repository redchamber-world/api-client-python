"""API: worlds"""

from typing import Optional

from ..models import PublicWorldList


class WorldsAPI:
    """API endpoints for worlds"""

    def __init__(self, client):
        self._client = client

    def list_worlds(self, skip: Optional[int] = None, limit: Optional[int] = None) -> PublicWorldList:
        """
        List your worlds

        Every world you own — public and private alike — newest first.
        """
        path = "/api/v1/public/worlds"
        answer = self._client._request(
            method="GET",
            path=path,
            params={"skip": skip, "limit": limit},
            json=None,
        )
        return self._client._model(answer, PublicWorldList)

    def search_worlds(self, q: str, skip: Optional[int] = None, limit: Optional[int] = None) -> PublicWorldList:
        """
        Search public worlds

        Public worlds whose name, description or location contains ``q``, newest first.
        """
        path = "/api/v1/public/worlds/search"
        answer = self._client._request(
            method="GET",
            path=path,
            params={"q": q, "skip": skip, "limit": limit},
            json=None,
        )
        return self._client._model(answer, PublicWorldList)

