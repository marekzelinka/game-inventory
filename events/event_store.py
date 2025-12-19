from events.event import Event


class EventStore[T]:
    def __init__(self) -> None:
        self._events: list[Event[T]] = []

    @property
    def events(self) -> list[Event[T]]:
        return self._events

    def append(self, event: Event[T]) -> None:
        self._events.append(event)

    def pop_event(self) -> Event[T]:
        return self._events.pop()
