from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .ports import PortDef


@dataclass
class Token:
    """The fundamental unit of energy and information flow in the physics field."""
    payload: Any

    trace: dict[str, Any] = field(default_factory=dict)


@dataclass
class PhysicsNode:
    """Base class for all static entities in the bipartite graph."""
    id: str

    name: str


@dataclass
class PhysicsDataNode(PhysicsNode):
    """
    Represents a storage location (Place) in the Petri net.
    It holds Tokens.
    """
    capacity: int = 1

    initial_tokens: int = 0

    initial_payload: Any = None


@dataclass
class PhysicsFuncNode(PhysicsNode):
    """
    Represents a transformation unit (Transition) in the Petri net.
    It consumes Tokens from inputs and produces Tokens to outputs.
    """
    input_ports: dict[str, PortDef] = field(default_factory=dict)

    output_ports: dict[str, PortDef] = field(default_factory=dict)
