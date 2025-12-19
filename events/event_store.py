from events.event import Event


class EventStore[T]:
    def __init__(self) -> None:
        self._events: list[Event[T]] = []

    def append(self, event: Event[T]) -> None:
        self._events.append(event)

    @property
    def events(self) -> list[Event[T]]:
        return self._events
