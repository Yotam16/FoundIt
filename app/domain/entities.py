from dataclasses import dataclass, field
from datetime import datetime
from typing import List
from uuid import UUID

from .value_objects import Location
from .enums import ItemCategory, ItemCondition, ItemStatus, ReportReason


@dataclass
class User:
    id: UUID
    phone_number: str
    reputation_score: int
    is_banned: bool
    created_at: datetime

    def can_post(self) -> bool:
        return not self.is_banned


@dataclass
class Item:
    id: UUID
    owner_id: UUID
    title: str
    description: str
    category: ItemCategory
    condition: ItemCondition
    location: Location
    status: ItemStatus
    created_at: datetime
    expires_at: datetime
    image_urls: List[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.title.strip():
            raise ValueError("Title cannot be empty.")

        if self.expires_at <= self.created_at:
            raise ValueError("Expiration must be after creation time.")

    def is_expired(self, now: datetime) -> bool:
        return now >= self.expires_at

    def mark_claimed(self):
        if self.status != ItemStatus.ACTIVE:
            raise ValueError("Only active items can be claimed.")
        self.status = ItemStatus.CLAIMED

    def mark_expired(self):
        if self.status == ItemStatus.ACTIVE:
            self.status = ItemStatus.EXPIRED


@dataclass
class Report:
    id: UUID
    item_id: UUID
    reporter_id: UUID
    reason: ReportReason
    created_at: datetime