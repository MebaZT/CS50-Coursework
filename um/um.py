import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    count = []
    if match := re.findall(r"(\bum\b)", s, re.IGNORECASE):
        count.extend(match)
    if count:
        return len(count)
    else:
        return 0


# Um? Mum? Is this that album where, um, umm, the clumsy alums play drums?

if __name__ == "__main__":
    main()
