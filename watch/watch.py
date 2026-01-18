import re
import sys


def main():
    print(parse(input("HTML: ").strip()))


def parse(s):
    if matches := re.search(r"^<iframe.*src=\"https?://(?:www\.)?youtube\.com/embed/([^\"]+)\".*</iframe>$", s):
        return shorten(matches.groups(1))

def shorten(link):
    return f"https://youtu.be/{link[0]}"



if __name__ == "__main__":
    main()
