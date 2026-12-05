from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .fluent import LazyResult  # NEW


@dataclass
class Router:
    """
    A dynamic input selector.

    It allows a task's argument to be selected at runtime from multiple
    upstream sources based on a selector value.
    """
    selector: LazyResult[Any]
    routes: dict[Any, LazyResult[Any]]
