from dataclasses import dataclass
from enum import StrEnum
from typing import Any


class ControlCommand(StrEnum):
    HALT = "HALT"  # Immediate shutdown
    DRAIN = "DRAIN"  # Shutdown after current tasks complete (Not yet implemented)
    ERROR = "ERROR"  # System-level critical error


@dataclass(frozen=True)
class SystemControlToken:
    """
    A special token that signals a lifecycle control command to the VM/Reactor.
    It is NOT a data token and should be handled by a special system bus.
    """
    command: ControlCommand
    payload: Any = None
