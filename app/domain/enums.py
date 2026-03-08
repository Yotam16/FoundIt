from enum import Enum


class ItemCategory(str, Enum):
    FURNITURE = "furniture"
    ELECTRONICS = "electronics"
    BOOKS = "books"
    APPLIANCES = "appliances"
    MISC = "misc"


class ItemCondition(str, Enum):
    NEW = "new"
    GOOD = "good"
    FAIR = "fair"
    POOR = "poor"


class ItemStatus(str, Enum):
    ACTIVE = "active"
    CLAIMED = "claimed"
    EXPIRED = "expired"
    REMOVED_BY_MODERATOR = "removed_by_moderator"


class ReportReason(str, Enum):
    SPAM = "spam"
    DANGEROUS = "dangerous"
    INAPPROPRIATE = "inappropriate"
    ALREADY_TAKEN = "already_taken"