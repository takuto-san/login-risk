from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Profile:
    account_id: str
    known_ips: frozenset[str]


@dataclass(frozen=True)
class RiskScore:
    score: int | None
    reason: Literal[
        "insufficient_history",
        "known_ip",
        "new_ip",
    ]