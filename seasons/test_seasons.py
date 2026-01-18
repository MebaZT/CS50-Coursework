from seasons import change
import pytest

def test_working_changes():
    assert change("2024-11-08") == 525600
    assert change("2023-11-08") == 1052640

def test_not_working_changes():
    with pytest.raises(ValueError):
        assert change("2024-11-32")
    with pytest.raises(ValueError):
        assert change("2030-12-20")

def test_invalid_change():
    with pytest.raises(ValueError):
        assert change("cat")
    with pytest.raises(ValueError):
        assert change("dog")
