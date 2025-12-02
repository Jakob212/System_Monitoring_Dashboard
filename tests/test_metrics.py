from app.metrics import get_system_metrics


def test_get_system_metrics_structure():
    metrics = get_system_metrics()
    expected_keys = {
        "cpu_percent",
        "memory_percent",
        "disk_percent",
        "top_processes",
        "uptime_seconds",
    }
    for key in expected_keys:
        assert key in metrics

    assert isinstance(metrics["top_processes"], list)
