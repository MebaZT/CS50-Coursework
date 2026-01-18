from jar import Jar
import pytest


def test_init():
    jar = Jar(10)
    assert jar.capacity == 10


def test_str():
    jar = Jar(12)
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(10)

    jar.deposit(5)
    assert jar.size == 5

    jar.deposit(2)
    assert jar.size == 7

    with pytest.raises(ValueError):
        assert jar.deposit(5)


def test_withdraw():
    jar = Jar(10)
    jar.deposit(10)

    jar.withdraw(4)
    assert jar.size == 6

    jar.withdraw(3)
    assert jar.size == 3

    jar.withdraw(3)
    assert jar.size == 0

    with pytest.raises(ValueError):
        assert jar.withdraw(1)
