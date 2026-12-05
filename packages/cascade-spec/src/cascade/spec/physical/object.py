from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Ref:
    """
    A physical reference to a data object stored in an external ObjectStore.
    This is the fundamental particle of the v3.1 Physics Layer.

    The Physics Layer (Reactor) only operates on Ref objects, never on the actual
    heavyweight payloads.
    """
    uri: str

    meta: dict[str, Any] = field(default_factory=dict)
