from typing import Any

from cascade.spec.components import EgressSpec
from cascade.spec.physical.nodes import PhysicsNode
from cascade.spec.physics.binding import implements


@implements(EgressSpec)
def standard_egress(io: EgressSpec.IO, node: PhysicsNode, resources: Any) -> None:
    """
    Standard Egress IC (Physical Exit).

    This node acts as a 'Black Hole' in the physical graph. It consumes a Token
    and teleports it to the 'system.egress_queue', allowing the Strategy layer
    to observe the result.

    Ports:
        - in: The token to export.
    """
    # 1. Get the Egress Queue
    queue = resources.get("system.egress_queue")

    # 2. Consume the token
    # Spec mapping: io.input_token -> inputs["in"]
    token = io.input_token

    if token:
        # 3. Export
        queue.put_nowait((node.id, token))

    # 4. Return empty (Evaporate)
    # Implicitly returns the empty 'outputs' dict created by @implements
