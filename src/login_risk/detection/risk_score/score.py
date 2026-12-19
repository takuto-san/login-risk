from login_risk.detection.risk_score.models import RiskScore, Trend


def score(ip: str, trend: Trend | None) -> RiskScore:
    if trend is None:
        return RiskScore(
            score=None,
            reason="insufficient_history",
        )

    if ip in trend.known_ips:
        return RiskScore(score=0, reason="known_ip")

    return RiskScore(score=10, reason="new_ip")