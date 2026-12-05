from __future__ import annotations

from typing import Any

from cascade.spec.dsl.fluent import LazyResult
from cascade.spec.dsl.jump import JumpSelector


def select_jump(routes: dict[str, LazyResult | None]) -> JumpSelector:
    """Creates a JumpSelector for explicit control flow."""
    return JumpSelector(routes=routes)


def bind(source: LazyResult, target: Any):
    """
    Statically binds a source task to a control flow target (e.g. JumpSelector).
    This creates a structural edge in the graph.
    """
    source._jump_selector = target
