import pytest
from fuel import convert
from fuel import gauge

def test_convert():
    assert convert("1/2") == 50
    assert convert("0/1") == 0
    assert convert("1/1000") == 0
    assert convert("0/1") == 0
    assert convert("10/10") == 100
    assert convert("1/1") == 100
    assert convert("1/3") == 33

def test_gauge():
    assert gauge(100) == "F"
    assert gauge(99.2) == "F"
    assert gauge(99) == "F"
    assert gauge(1) == "E"
    assert gauge(0.1) == "E"
    assert gauge(10) == "10%"
    assert gauge(98) == "98%"

def test_error():
    with pytest.raises(ValueError):
        convert("-1/2")
def test_zero_error():
    with pytest.raises(ZeroDivisionError):
        convert("101/0")
