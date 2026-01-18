from bank import value


def test_value():
    assert value("hello") == 0
    assert value("hey") == 20
    assert value("") == 100
def test_numbers():
    assert value("1") == 100
def test_capital():
    assert value("Hello, World.") == 0
    assert value(" Broooo, I am doing") == 100
    assert value(" Hey, brother") == 20

