"""API: assets"""

from ..models import PublicAssetList


class AssetsAPI:
    """API endpoints for assets"""

    def __init__(self, client):
        self._client = client

    def list_assets(self) -> PublicAssetList:
        """
        List your assets

        Your asset library (metadata only), newest first.
        """
        path = "/api/v1/public/assets"
        answer = self._client._request(
            method="GET",
            path=path,
            params=None,
            json=None,
        )
        return self._client._model(answer, PublicAssetList)

