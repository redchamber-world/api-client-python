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


class PublicCheck(BaseModel):
    """What a publish of the project would refuse that its files already tell — the rules
Creator Studio's Check runs. Nothing is changed."""
    ok: bool
    kind: Optional[str] = None
    runtime: Optional[str] = None
    title: str
    files: Optional[int] = None
    size_bytes: Optional[int] = None
    findings: List[PublicFinding]
    not_checked: List[str]


class PublicFinding(BaseModel):
    """One finding of a check: what a publish would refuse (`error`), or what will not work as
you expect (`warning`)."""
    level: str
    code: str
    path: Optional[str] = None
    line: Optional[int] = None
    message: str
    detail: Optional[str] = None


class PublicGithubImport(BaseModel):
    """A GitHub repository, to import as a new project or to check before it is imported. A
private repository is read with the GitHub account connected in Creator Studio."""
    url: str
    branch: Optional[str] = None
    subpath: Optional[str] = None
    title: Optional[str] = None


class PublicImportWarning(BaseModel):
    """Something an import could not bring over as it was."""
    code: str
    path: Optional[str] = None


class PublicImportedProject(BaseModel):
    """The project an import made."""
    project_id: UUID
    title: str
    imported_files: int
    settings_drafted: bool
    warnings: List[PublicImportWarning]


class PublicJob(BaseModel):
    """One of your jobs — an import, a check before an import, a pull from GitHub, an update of
a project from a ZIP file — while it runs and for 24 hours after it ended."""
    job_id: UUID
    kind: str
    state: str
    stage: Optional[str] = None
    started_at: datetime
    finished_at: Optional[datetime] = None
    project: Optional[PublicImportedProject] = None
    check: Optional[PublicCheck] = None
    pull: Optional[PublicPull] = None
    update: Optional[PublicUpdate] = None
    error: Optional[PublicJobError] = None


class PublicJobError(BaseModel):
    """Why a job failed: its own code, the sentence Creator Studio shows a creator for it, and —
when another job of yours was running — which one."""
    code: str
    message: str
    running_job_id: Optional[UUID] = None


class PublicJobStarted(BaseModel):
    """A job, started: read it by its id until it is `done` or `failed`."""
    job_id: UUID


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


class PublicPublish(BaseModel):
    """A release of the project to publish, with your declaration. Its kind, listing and
permissions are the ones the project's `redchamber.json` holds, and its name the listing's
title — or, when that title is blank, the project's own name; its description and tags are
the project's own, set in its settings in Creator Studio; what it sells is the one its
`redchamber.plan.json` holds."""
    version_bump: Optional[str] = None
    notes: Optional[str] = None
    visibility: Optional[str] = None
    destination: Optional[str] = None
    preview_before_going_live: Optional[bool] = None
    hold_before_review: Optional[bool] = None
    owns_rights: bool
    label_truthful: bool
    no_offplatform_checkout: bool
    permissions_match: bool


class PublicPublished(BaseModel):
    """The release a publish made, and its state: `building` while it is built; then it is
reviewed, and once approved it goes live — or waits `ready` for your go-live."""
    release_id: UUID
    version: str
    state: str
    world_id: Optional[UUID] = None
    url: Optional[str] = None


class PublicPull(BaseModel):
    """What a pull brought in from GitHub."""
    status: str
    github_commit: str


class PublicRelease(BaseModel):
    """One release of a project."""
    id: UUID
    project_id: UUID
    version: str
    state: str
    kind: str
    runtime: str
    destination: str
    notes: Optional[str] = None
    preview_before_going_live: bool
    hold_before_review: bool
    build_error: Optional[str] = None
    scan: Optional[PublicScan] = None
    review_result: Optional[str] = None
    review_notes: Optional[str] = None
    review_queue_position: Optional[int] = None
    review_queue_total: Optional[int] = None
    created_at: datetime
    updated_at: datetime
    published_at: Optional[datetime] = None
    retired_at: Optional[datetime] = None


class PublicReleaseList(BaseModel):
    """A project's releases, newest first, and the one that is live."""
    releases: List[PublicRelease]
    total: int
    live_release_id: Optional[UUID] = None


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


class PublicScan(BaseModel):
    """The scan of a release's files, before it is released."""
    verdict: str
    findings: List[PublicScanFinding]


class PublicScanFinding(BaseModel):
    """One thing the scan of a release's files found."""
    rule: str
    severity: str
    path: str
    line: Optional[int] = None
    detail: str


class PublicUpdate(BaseModel):
    """What an update brought into the project from a ZIP file."""
    status: str
    backup_branch: Optional[str] = None
    settings_drafted: bool


class PublicUpload(BaseModel):
    """An upload of a ZIP file, started. PUT each part of the file to its address — part `n` is
the file's bytes from `(n - 1) × part_size`, `part_size` of them or the rest — within an hour,
and keep the `ETag` header each PUT answers. Then hand `upload_id`, `multipart_upload_id` and
every part's number and `ETag` to an import or a check of the file, or to an update of a
project from it."""
    upload_id: UUID
    multipart_upload_id: str
    part_size: int
    parts: List[PublicUploadPart]


class PublicUploadPart(BaseModel):
    """One part of an upload: PUT the part's bytes to its address."""
    part_number: int
    url: str


class PublicUploadStart(BaseModel):
    """The ZIP file you are about to upload."""
    size: int
    project_id: Optional[UUID] = None


class PublicUploadedPart(BaseModel):
    """A part of the ZIP file, uploaded."""
    part_number: int
    etag: str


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


class PublicZipImport(BaseModel):
    """An uploaded ZIP file, to import as a new project or to check before it is imported."""
    upload_id: UUID
    multipart_upload_id: str
    parts: List[PublicUploadedPart]
    title: Optional[str] = None


class PublicZipUpdate(BaseModel):
    """An uploaded ZIP file, to bring into a project as a new version of its files."""
    upload_id: UUID
    multipart_upload_id: str
    parts: List[PublicUploadedPart]
    mode: Optional[str] = None
