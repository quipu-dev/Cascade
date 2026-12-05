from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .fingerprint import Fingerprint


class ArgumentKind(str, Enum):
    """
    Defines the kind of an argument, aligning with Python's inspect.Parameter kinds
    and the Stitcher specification.
    """
    POSITIONAL_ONLY = "POSITIONAL_ONLY"
    POSITIONAL_OR_KEYWORD = "POSITIONAL_OR_KEYWORD"
    VAR_POSITIONAL = "VAR_POSITIONAL"  # *args
    KEYWORD_ONLY = "KEYWORD_ONLY"
    VAR_KEYWORD = "VAR_KEYWORD"  # **kwargs


@dataclass(frozen=True)
class ArgumentDef:
    """
    A specific definition of a single argument in a task's signature.
    Designed to be serializable.
    """
    name: str
    kind: ArgumentKind
    annotation: str | None = None
    default_value_repr: str | None = None


@dataclass(frozen=True)
class TaskDef:
    """
    The static intermediate representation (IR) of a Task.
    This separates the 'definition' of what a task is from the 'node'
    of where it is used in a graph.
    """
    name: str
    args: list[ArgumentDef]
    # The stable semantic identity of this task definition.
    # Must contain keys like 'canonical_code_structure_hash'.
    fingerprint: Fingerprint
    return_annotation: str | None = None
    docstring: str | None = None
    is_async: bool = False
    # Execution mode (e.g. "blocking", "compute") derived from the task definition
    mode: str = "blocking"


@dataclass(frozen=True)
class NodeIR:
    """
    Intermediate Representation of a Task instantiation in the logical graph.
    This is the input to the Compiler Backend.
    """
    current_node_instance_hash: str

    name: str

    task: TaskDef

    # "task" | "map" | "param"
    type: str = "task"

    # The logical UUID from the high-level DSL (LazyResult), if available.
    logical_id: str | None = None

    # V2 Argument Specification: Separated for clarity and determinism
    args: list[Any] = field(default_factory=list)
    kwargs: dict[str, Any] = field(default_factory=dict)

    constraints: dict[str, Any] = field(default_factory=dict)

    # The ID of the node that determines if this node should run
    condition: str | None = None

    # IDs of nodes that must complete before this node starts (Sequence dependency)
    dependencies: list[str] = field(default_factory=list)

    # Configuration for iterative jumps (if any)
    # Format: {"target_key": "target_node_id", ...}
    flow_control: dict[str, Any] | None = None

    # Metadata for retry policies, caching, etc.
    retry_policy: dict[str, Any] | None = None
    cache_policy: Any | None = None


@dataclass(frozen=True)
class GraphIR:
    """A collection of NodeIRs representing the full logical workflow."""
    nodes: list[NodeIR] = field(default_factory=list)

    # The logical UUIDs of the LazyResults that were the entry points for generation.
    root_logical_ids: list[str] = field(default_factory=list)
