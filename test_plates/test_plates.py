from plates import is_valid

def test_is_valid():
    assert is_valid("CS50") == True
    assert is_valid("hey") == True
    assert is_valid("CS05") == False
    assert is_valid("Mebaaa") == True
    assert is_valid("Mebaaaa") == False
    assert is_valid("") == False
    assert is_valid("523212") == False
    assert is_valid("CS1231") == True
    assert is_valid("CS123s") == False
    assert is_valid("CS1#21") == False
