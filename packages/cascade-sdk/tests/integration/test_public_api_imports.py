import pytest


def test_core_components_are_accessible_from_top_level():
    """
    Verifies that essential classes from cascade-engine and other core packages
    are importable from the `cascade` namespace directly.
    """
    try:
        from cascade.sdk import (
            DependencyMissingError,
            Engine,
            EventBus,
            LocalExecutor,
            NativeSolver,
        )
    except ImportError as e:
        pytest.fail(f"Failed to import core components from top-level 'cascade': {e}")

    # Dummy assertion to ensure the test runs if imports succeed
    assert Engine is not None
    assert EventBus is not None
    assert NativeSolver is not None
    assert LocalExecutor is not None
    assert DependencyMissingError is not None


def test_accessing_non_existent_attribute_raises_attribute_error():
    """
    Ensures that accessing a truly non-existent attribute on the cascade module
    raises a standard AttributeError, not an error from the provider system.
    """
    import cascade.sdk as cs

    with pytest.raises(
        AttributeError,
        match="module 'cascade.sdk' has no attribute 'ThisClassShouldNotExist'",
    ):
        _ = cs.ThisClassShouldNotExist
