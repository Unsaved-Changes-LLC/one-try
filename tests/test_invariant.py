"""The premise probe: if this passes, the joke is real."""
import pytest

from one_try.models import attempt_state
from one_try.rules import RetryRefused, retry


def test_invariant_holds():
    """A retry is refused: the first failure was final."""
    with pytest.raises(RetryRefused):
        retry(1)


def test_retry_refused_on_every_call():
    """There is no attempt number that unlocks a retry."""
    for n in (1, 2, 3, 99):
        with pytest.raises(RetryRefused):
            retry(n)


def test_no_retrying_state_exists():
    """A failed job cannot be represented as retrying: the enum has no such member."""
    members = {m.name.lower() for m in attempt_state}
    assert "retrying" not in members
