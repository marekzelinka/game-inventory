from events.event import Event, EventType
from events.store import EventStore


class Inventory:
    def __init__(self, store: EventStore[str]) -> None:
        self.store = store

    def add_item(self, item: str) -> None:
        self.store.append(Event(EventType.ITEM_ADDED, item))
