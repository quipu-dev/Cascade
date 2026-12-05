from typing import Any

from cascade.spec.components import ResourceRequestorSpec
from cascade.spec.physical.nodes import PhysicsNode, Token
from cascade.spec.physics.binding import implements


@implements(ResourceRequestorSpec)
def resource_requestor(
    io: ResourceRequestorSpec.IO, node: PhysicsNode, resources: Any
) -> None:
    """
    Acts as a Tag Injector.
    Takes a raw amount (from a Const Probe) and wraps it in a Token
    tagged with this node's ID (or a configured tag).

    In the Builder, we will map this node's ID to something that correlates
    with the Task ID, so the Broker can route the Grant back.
    """
    amount_token = io.amount
    assert amount_token is not None, "Amount token missing"

    # Sovereignty Update: We inject the requestor's ID into the trace.
    # The Allocator will use this to route the Grant to the correct dedicated port.
    trace = amount_token.trace.copy()
    trace["requestor_id"] = node.id

    io.req_out = Token(payload=amount_token.payload, trace=trace)
