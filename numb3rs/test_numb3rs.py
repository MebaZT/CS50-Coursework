from numb3rs import validate

def test_validate():
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True
    assert validate("01.0.0.0") == False
    assert validate("1.1.1.1") == True
    assert validate("2.256.25.20") == False
    assert validate("2.255.25.20") == True
