from collections import Counter
from functools import cache

from events.event import Event, EventType
from events.store import EventStore


class Inventory:
    def __init__(self, store: EventStore[str]) -> None:
        self.store: EventStore[str] = store

    @cache
    def get_items(self) -> list[tuple[str, int]]:
        counts = Counter[str]()
        for event in self.store.events:
            match event.type:
                case EventType.ITEM_ADDED:
                    counts[event.data] += 1
                case EventType.ITEM_REMOVED:
                    counts[event.data] -= 1
        return [(item, count) for item, count in counts.items() if count > 0]

    def _invalidate_items_cache(self) -> None:
        self.get_items.cache_clear()

    def get_count(self, item: str) -> int:
        return dict(self.get_items()).get(item, 0)

    def add_item(self, item: str) -> None:
        self.store.append(Event(EventType.ITEM_ADDED, item))
        self._invalidate_items_cache()

    def remove_item(self, item: str) -> None:
        # check if item is in the intentory
        if self.get_count(item) <= 0:
            raise ValueError(f"{item} not in inventory")
        self.store.append(Event(EventType.ITEM_REMOVED, item))
        # recalculate items count
        self._invalidate_items_cache()
