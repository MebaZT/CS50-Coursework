from working import convert
import pytest

def test_both_convert():
    assert convert("10:00 AM to 5:10 PM") == "10:00 to 17:10"
    assert convert("6:50 AM to 4:00 PM") == "06:50 to 16:00"
    assert convert("10:00 AM to 5:10 PM") == "10:00 to 17:10"

def test_one_convert():
    assert convert("9 AM to 4:50 PM") == "09:00 to 16:50"
    assert convert("3:45 PM to 5 AM") == "15:45 to 05:00"
    assert convert("1 AM to 5:10 PM") == "01:00 to 17:10"

def test_none_convert():
    assert convert("1 AM to 5 PM") == "01:00 to 17:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("3 PM to 10 PM") == "15:00 to 22:00"
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"

def test_error_convert():
    with pytest.raises(ValueError):
        convert("1 AM - 5 PM")
    with pytest.raises(ValueError):
        convert("13 AM to 6 PM")

