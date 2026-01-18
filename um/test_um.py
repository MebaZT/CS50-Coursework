from um import count

def test_1_count():
    assert count("um") == 1
    assert count("UM") == 1
    assert count("hello um, world") == 1
def test_0_count():
    assert count("") == 0
    assert count("hello, world") == 0
    assert count("hello umbrella") == 0
def test_2_or_more_count():
    assert count("um hello um, world \"um\" is said too much umbrella um somethimes um") == 5
    assert count("\"um,\" hello? um world") == 2


