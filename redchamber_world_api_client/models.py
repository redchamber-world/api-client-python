"""The models of the RedChamber World API client for Python"""

from __future__ import annotations

from datetime import datetime
from typing import List, Optional
from uuid import UUID

from pydantic import BaseModel


class PublicAsset(BaseModel):
    """An asset in the owner's library (metadata only — never a fetchable file URL)."""
    id: UUID
    name: Optional[str] = None
    asset_type: str
    content_type: Optional[str] = None
    size_bytes: int
    license: Optional[str] = None
    source: str
    created_at: Optional[datetime] = None


class PublicAssetList(BaseModel):
    """PublicAssetList"""
    assets: List[PublicAsset]
    total: int


class PublicListing(BaseModel):
    """One of the owner's creator listings in the store, at any moderation state."""
    id: UUID
    slug: str
    name: str
    product_type: Optional[str] = None
    petal_price: Optional[int] = None
    license: Optional[str] = None
    moderation_status: Optional[str] = None
    unpublish_reason: Optional[str] = None
    held_by: Optional[List[str]] = None
    is_active: bool
    is_purchasable: bool
    sold_count: int


class PublicListingList(BaseModel):
    """PublicListingList"""
    listings: List[PublicListing]
    total: int
    page: int
    limit: int
    has_more: bool


class PublicSale(BaseModel):
    """A sale of one of the owner's listings that stands — a delivered order not taken back with
its money reversed. The creator's USD share of a sale is shown in the creator's payouts, not
in this answer."""
    order_id: UUID
    item_id: UUID
    sold_at: datetime


class PublicSaleList(BaseModel):
    """PublicSaleList"""
    sales: List[PublicSale]
    next_after: Optional[UUID] = None


class PublicWorld(BaseModel):
    """A world (the owner's view for their own worlds; the public view in search)."""
    id: UUID
    owner_id: UUID
    name: str
    description: Optional[str] = None
    world_type: str
    visibility: str
    tags: List[str]
    thumbnail_url: Optional[str] = None
    is_published: bool
    status: str
    view_count: int
    like_count: int
    created_at: datetime
    updated_at: datetime


class PublicWorldList(BaseModel):
    """PublicWorldList"""
    worlds: List[PublicWorld]
    total: int
    skip: int
    limit: int
