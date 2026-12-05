from typing import Any, Protocol

from ..ir.graph import NodeIR
from .model import SubGraph


class ExpansionPolicy(Protocol):
    """
    Protocol defining the Phase 1 (Materialization) contract.
    Policies implementing this are responsible for creating physical nodes
    based on logical IR without establishing cross-subgraph connections.
    """
    def expand(self, ctx: Any, node_ir: NodeIR, subgraph: SubGraph) -> None: ...


class WiringPolicy(Protocol):
    """
    Protocol defining the Phase 2 (Wiring) contract.
    Policies implementing this are responsible for establishing connections
    between pre-existing nodes once the physical structure is locked.
    """
    def setup_globals(self, ctx: Any) -> None: ...
    def apply(self, ctx: Any, node_ir: NodeIR, subgraph: SubGraph) -> None: ...


class ResourcePrism(Protocol):
    """
    A high-level interface for resource-specific compilation strategies.
    It defines how a logical resource requirement is refracted into
    physical topology (allocators, ledgers, etc.).
    """
    def ensure_globals(self, ctx: Any, res_def: Any) -> None: ...
    def expand_task(
        self, ctx: Any, node_ir: NodeIR, subgraph: SubGraph, res_name: str, amount: Any
    ) -> None: ...
    def wire_task(
        self, ctx: Any, node_ir: NodeIR, subgraph: SubGraph, res_name: str, amount: Any
    ) -> None: ...
