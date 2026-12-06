import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from studiq.services.metrics_service import calculate_metrics

def test_calculate_metrics():
    orig = "kata " * 8500
    summ = "kata " * 1250
    res = calculate_metrics(orig, summ, reading_speed=200)
    assert res["original_words"] == 8500
    assert res["summary_words"] == 1250
    assert res["reduced_words"] == 7250
    assert res["reduction_percentage"] == 85.3
    assert res["estimated_time_saved"] == 36.2