from collections import Counter, defaultdict

from events.event import Event, EventType
from events.item import Item


def get_most_collected_items(
    events: list[Event[Item]], top_n: int = 5
) -> list[tuple[str, int]]:
    """Returns the top `n` most frequently added items of current inventory."""
    counts = Counter[str]()
    for event in events:
        if event.type is EventType.ITEM_ADDED:
            counts[event.data.name] += 1
    return counts.most_common(top_n)


def get_item_origins(events: list[Event[Item]]) -> dict[str, set[str]]:
    """Returns origins of each item of current inventory."""
    origins: dict[str, set[str]] = defaultdict(set)
    for event in events:
        if event.type is EventType.ITEM_ADDED:
            origins[event.data.name].add(event.data.origin)
    return origins


def get_current_inventory_total_weight(events: list[Event[Item]]) -> float:
    """Sums up the total weight of current inventory."""
    total_weight = 0.0
    for event in events:
        match event.type:
            case EventType.ITEM_ADDED:
                total_weight += event.data.weight
            case EventType.ITEM_REMOVED:
                total_weight -= event.data.weight
    return total_weight


def get_recent_activity(events: list[Event[Item]], last_n: int = 5) -> list[str]:
    """Returns a last `n` actions of current inventory."""
    entries: list[str] = []
    for event in sorted(events, key=lambda event: event.timestamp, reverse=True)[
        :last_n
    ]:
        action = "Added" if event.type is EventType.ITEM_ADDED else "Removed"
        time = event.timestamp.strftime("%H:%M")
        entries.append(f"{action} {repr(event.data.name)} at {time}")
    return entries


def get_inventory_quality(events: list[Event[Item]]) -> list[tuple[str, int]]:
    """Returns the rarity distribution of current inventory soreted by item count."""
    counts = Counter[str]()
    for event in events:
        if event.type is EventType.ITEM_ADDED:
            counts[event.data.rarity] += 1
    return counts.most_common()
