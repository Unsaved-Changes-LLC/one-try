"""The premise probe: if this passes, the joke is real."""
import pytest
from one_try.rules import retry
from one_try.rules import RetryRefused


def test_invariant_holds():
    with pytest.raises(RetryRefused):
        retry(1)
