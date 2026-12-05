from __future__ import annotations

import cascade.sdk as cs
import pytest


@cs.task
def generate_range(n: int) -> list[int]:
    return list(range(n))


@cs.task
def double(x: int) -> int:
    return x * 2


@cs.task
def sum_all(numbers: list[int]) -> int:
    return sum(numbers)


@pytest.mark.asyncio
async def test_map_reduce_pipeline(engine):
    """
    Test the flow: generate -> map(double) -> sum_all.
    This verifies if a MappedLazyResult can be passed directly to a downstream task
    and is correctly resolved as a list of values.
    """
    # 1. Generate dynamic input: [0, 1, 2, 3, 4]
    nums = generate_range(5)

    # 2. Map: [0, 2, 4, 6, 8]
    doubled_nums = double.map(x=nums)

    # 3. Reduce: 20
    total = sum_all(numbers=doubled_nums)

    result = await engine.run(total)

    assert result == 20
