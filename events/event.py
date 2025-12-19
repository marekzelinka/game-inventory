from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum, auto


class EventType(StrEnum):
    ITEM_ADDED = auto()
    ITEM_REMOVED = auto()


@dataclass(frozen=True)
class Event[T = str]:
    type: EventType
    data: T
    timestamp: datetime = field(default_factory=datetime.now)
