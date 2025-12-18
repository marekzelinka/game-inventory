from events.event import Event, EventType


class EventStore[T]:
    def __init__(self) -> None:
        self._events: list[Event[T]] = []

    def append(self, event: Event[T]) -> None:
        self._events.append(event)

    def get_events(self, type: EventType | None = None) -> list[Event[T]]:
        return list(
            filter(
                lambda event: event.type is type if type is not None else True,
                self._events,
            )
        )
