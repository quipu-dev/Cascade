from __future__ import annotations

from typing import TYPE_CHECKING, Any, Protocol

from cascade.execution.graph.model.model import Node
from cascade.spec.dsl.constraint import GlobalConstraint

if TYPE_CHECKING:
    from ..resources.manager import ResourceManager


class HandlerContext(Protocol):
    """
    Defines the services a ConstraintHandler can request from its manager.
    This acts as an inversion of control mechanism to break circular dependencies.
    """
    def request_wakeup(self, delay: float) -> None: ...
    def get_resource_manager(self) -> ResourceManager: ...


class ConstraintHandler(Protocol):
    """
    Protocol for a pluggable handler that implements the logic for a specific
    type of global constraint (e.g., "pause", "rate_limit").
    """
    def handles_type(self) -> str:
        """Returns the constraint type this handler is responsible for."""
        ...

    def on_constraint_add(
        self, constraint: GlobalConstraint, context: HandlerContext
    ) -> None:
        """Called when a new constraint of this type is added or updated."""
        ...

    def on_constraint_remove(
        self, constraint: GlobalConstraint, context: HandlerContext
    ) -> None:
        """Called when a constraint is removed."""
        ...

    def check_permission(
        self, task: Node, constraint: GlobalConstraint, context: HandlerContext
    ) -> bool:
        """
        Evaluates the constraint against the given task.
        Returns: True if permitted, False if deferred.
        """
        ...

    def append_requirements(
        self,
        task: Node,
        constraint: GlobalConstraint,
        requirements: dict[str, Any],
        context: HandlerContext,
    ) -> None:
        """
        Allows the handler to inject dynamic resource requirements for the task.
        Modifies the 'requirements' dictionary in-place.
        """
        ...
