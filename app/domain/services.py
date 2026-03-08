from datetime import timedelta
from .enums import ItemCategory


class ExpirationPolicy:

    CATEGORY_EXPIRATION = {
        ItemCategory.FURNITURE: timedelta(hours=72),
        ItemCategory.ELECTRONICS: timedelta(hours=24),
        ItemCategory.BOOKS: timedelta(hours=48),
        ItemCategory.APPLIANCES: timedelta(hours=48),
        ItemCategory.MISC: timedelta(hours=36),
    }

    @classmethod
    def calculate_expiration(cls, category: ItemCategory, created_at):
        duration = cls.CATEGORY_EXPIRATION.get(category)

        if not duration:
            raise ValueError("No expiration policy defined for this category.")

        return created_at + duration