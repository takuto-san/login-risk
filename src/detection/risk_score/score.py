from detection.risk_score.models import Profile, RiskScore


def score(ip: str, profile: Profile | None) -> RiskScore:
    if profile is None:
        return RiskScore(
            score=None,
            reason="insufficient_history",
        )

    if ip in profile.known_ips:
        return RiskScore(score=0, reason="known_ip")

    return RiskScore(score=10, reason="new_ip")