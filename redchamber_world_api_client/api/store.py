"""API: store"""

from typing import Optional
from uuid import UUID

from ..models import PublicListingList, PublicSaleList


class StoreAPI:
    """API endpoints for store"""

    def __init__(self, client):
        self._client = client

    def list_listings(self, page: Optional[int] = None, limit: Optional[int] = None) -> PublicListingList:
        """
        List your store listings

        Your creator listings, at any moderation state (a held one says why).
        """
        path = "/api/v1/public/store/listings"
        answer = self._client._request(
            method="GET",
            path=path,
            params={"page": page, "limit": limit},
            json=None,
        )
        return self._client._model(answer, PublicListingList)

    def list_sales(self, limit: Optional[int] = None, after: Optional[UUID] = None) -> PublicSaleList:
        """
        List your store sales

        Each sale of your listings that stands (a delivered order not taken back with its money
reversed), in order-id order, a page at a time after ``after`` (``next_after`` of the
previous page).
        """
        path = "/api/v1/public/store/sales"
        answer = self._client._request(
            method="GET",
            path=path,
            params={"limit": limit, "after": after},
            json=None,
        )
        return self._client._model(answer, PublicSaleList)

