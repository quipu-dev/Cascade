import cascade.sdk as cs
import pytest
from cascade.execution.graph.model.exceptions import StaticGraphError


@pytest.mark.asyncio
async def test_task_returning_lazy_result_is_forbidden_at_runtime(engine):
    """
    Verifies that the Executor rejects the anti-pattern of a task
    returning a LazyResult at runtime. This violates the static, declarative nature
    of Cascade graphs and the new explicit control flow model.
    """
    @cs.task
    def task_b():
        return "B"

    @cs.task
    def task_a_violating():
        return task_b()

    workflow = task_a_violating()

    # Use default engine fixture
    with pytest.raises(
        StaticGraphError,
        match="Task 'task_a_violating' illegally returned a LazyResult",
    ):
        await engine.run(workflow)
