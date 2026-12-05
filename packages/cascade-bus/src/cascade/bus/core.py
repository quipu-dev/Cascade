from __future__ import annotations

from collections import defaultdict
from typing import Any, Callable

from cascade.spec import EventIR

from .events import Event

Handler = Callable[[Any], None]


class EventBus:
    """A simple in-memory event bus for dispatching events to subscribers."""
    def __init__(self):
        self._subscribers: dict[type[Event], list[Handler]] = defaultdict(list)
        self._wildcard_subscribers: list[Handler] = []

    def subscribe(self, event_type: type[Event], handler: Handler):
        """Register a handler for a specific event type."""
        if event_type is Event:
            self._wildcard_subscribers.append(handler)
        else:
            self._subscribers[event_type].append(handler)

    def publish(self, event: Event):
        """Dispatch an event to all relevant subscribers."""
        handlers = self._subscribers.get(type(event), [])
        for handler in handlers:
            handler(event)
        for handler in self._wildcard_subscribers:
            handler(event)

    def publish_ir(self, ir: EventIR):
        """
        Hydrates an EventIR into a rich Event object and publishes it.
        This serves as the translation layer between the raw physical world (IR)
        and the rich logical world (Events).
        """
        event = Event.from_ir(ir)
        self.publish(event)
