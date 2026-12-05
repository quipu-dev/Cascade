from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ResourceDef:
    """Defines a single resource type available in the environment."""
    name: str
    capacity: int = 1
    type: str = "discrete"


@dataclass(frozen=True)
class EnvironmentDef:
    """
    Defines the boundary conditions and objective reality of the physical field.
    It lists all available resources and their capacities.
    The Compiler uses this to instantiate D_res nodes.
    """
    resources: list[ResourceDef] = field(default_factory=list)
