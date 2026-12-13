"""Behavioural tests: tenant isolation, idempotency, rule enforcement."""
import pytest
from one_try.models import agent_attempt, attempt_state
from one_try.store import Store
from one_try.rules import validate_price
from one_try.models import TenantViolation, DomainError


def test_schema_has_columns():
    from one_try.models import SCHEMA
    assert "agent_attempt" in SCHEMA
    assert len(SCHEMA["agent_attempt"]) >= 2


def test_add_and_read_back():
    st = Store()
    row = agent_attempt()
    st.add("t1", "agent_attempt", row)
    assert len(st.all("t1", "agent_attempt")) == 1


def test_tenant_isolation():
    st = Store()
    st.add("t1", "agent_attempt", agent_attempt())
    assert st.all("t2", "agent_attempt") == []


def test_empty_tenant_refused():
    st = Store()
    with pytest.raises(TenantViolation):
        st.add("", "agent_attempt", agent_attempt())


def test_idempotent_same_row():
    st = Store()
    a = agent_attempt()
    st.add("t1", "agent_attempt", a)
    st.add("t1", "agent_attempt", a)
    assert len(st.all("t1", "agent_attempt")) == 1


def test_negative_price_refused():
    with pytest.raises(DomainError):
        validate_price(-1.0)


def test_nan_price_refused():
    with pytest.raises(DomainError):
        validate_price(float('nan'))


def test_valid_price_accepted():
    assert validate_price(12.5) == 12.5



def test_enum_members():
    assert attempt_state('attempted').value == 'attempted'
