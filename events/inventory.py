from collections import Counter
from functools import cache

from events.event import Event, EventType
from events.event_store import EventStore
from events.item import Item
from events.projections import get_current_inventory_total_weight


class Inventory:
    """Models a game inventory that holds items."""

    def __init__(self, store: EventStore[Item], capacity_limit: float = 10.0) -> None:
        self.store: EventStore[Item] = store
        self.capacity_limit = capacity_limit

    @cache
    def get_items(self) -> list[tuple[str, int]]:
        """Gets the name and count of each item in the inventry."""
        counts = Counter[str]()
        for event in self.store.events:
            name = event.data.name
            match event.type:
                case EventType.ITEM_ADDED:
                    counts[name] += 1
                case EventType.ITEM_REMOVED:
                    counts[name] -= 1
        return [(item, count) for item, count in counts.items() if count > 0]

    def _invalidate_items_cache(self) -> None:
        self.get_items.cache_clear()

    def get_count(self, item: str) -> int:
        """Gets the count of the item in the inventory, or 0 if not found."""
        return dict(self.get_items()).get(item, 0)

    def add_item(self, item: Item) -> None:
        """Add an "add item" event to event store."""
        total_weight = get_current_inventory_total_weight(self.store.events)
        if total_weight + item.weight > self.capacity_limit:
            raise ValueError("Inventory is full")
        self.store.append(Event(EventType.ITEM_ADDED, item))
        # recalculate items count
        self._invalidate_items_cache()

    def remove_item(self, item: Item) -> None:
        # check if item is in the intentory
        if self.get_count(item.name) <= 0:
            raise ValueError(f"{item} not in inventory")
        self.store.append(Event(EventType.ITEM_REMOVED, item))
        # recalculate items count
        self._invalidate_items_cache()

    def undo_last_action(self) -> None:
        self.store.pop_event()
        # recalculate items count
        self._invalidate_items_cache()
