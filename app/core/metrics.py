from collections import defaultdict

_metrics = defaultdict(int)

def increment_metric(category: str):
    _metrics[category] += 1

def get_metrics():
    return dict(_metrics)
