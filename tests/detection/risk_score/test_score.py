from detection.risk_score import Profile, RiskScore, score


def test_insufficient_history() -> None:
    assert score("192.0.2.10", None) == RiskScore(
        score=None,
        reason="insufficient_history",
    )


def test_known_ip() -> None:
    profile = Profile(
        account_id="u1",
        known_ips=frozenset({"192.0.2.10"}),
    )

    assert score("192.0.2.10", profile) == RiskScore(
        score=0,
        reason="known_ip",
    )


def test_new_ip() -> None:
    profile = Profile(
        account_id="u1",
        known_ips=frozenset({"192.0.2.10"}),
    )

    assert score("203.0.113.10", profile) == RiskScore(
        score=10,
        reason="new_ip",
    )