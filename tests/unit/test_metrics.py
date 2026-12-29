"""Metric registry tests."""

from robustera.metrics import METRICS, get_metric


def test_metrics_all_have_descriptions() -> None:
    missing = [name for name in METRICS.names() if not get_metric(name).description.strip()]
    assert not missing, f"metrics without a description: {missing}"
