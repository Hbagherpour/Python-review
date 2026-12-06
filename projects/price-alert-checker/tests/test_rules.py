import pytest
from checker.rules import is_triggered

def test_is_triggered_above():
    assert is_triggered(0.95, "above", 0.90) == True
    assert not is_triggered(0.85, "above", 0.90)

def test_is_triggered_below():
    assert is_triggered(0.85, "below", 0.90) == True
    assert not is_triggered(0.95, "below", 0.90)

def test_is_triggered_edge_case():
    assert not is_triggered(0.90, "above", 0.90)
    assert not is_triggered(0.90, "below", 0.90)

def test_is_triggered_unknown_condition():
    with pytest.raises(ValueError):
        is_triggered(0.95, "unknown", 0.90)