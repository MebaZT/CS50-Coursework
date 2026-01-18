import pytest
import sys
from twttr import shorten

def test_shorten():
    assert shorten("twitter") == "twttr"
    assert shorten("hello") == "hll"
    assert shorten("1 and 2") == "1 nd 2"
    assert shorten("is he ok?") == "s h k?"
    assert shorten("Bruh, What are you doing") == "Brh, Wht r y dng"
    assert shorten("Hey I am Elmo") == "Hy  m lm"

