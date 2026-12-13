"""Domain model generated from the seed's own SQL DDL."""
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class DomainError(Exception):
    """Base error for all rule violations in this package."""


class TenantViolation(DomainError):
    """Raised when a record is touched across a tenant boundary."""


class attempt_state(str, Enum):
    ATTEMPTED = "attempted"
    FAILED_FINAL = "failed_final"

@dataclass
class agent_attempt:
    id: str = None
    tenant_id: str = ""
    job_key: str = ""
    price: float = 0.0
    state: str = ""


SCHEMA = {'agent_attempt': ['id', 'tenant_id', 'job_key', 'price', 'state']}

