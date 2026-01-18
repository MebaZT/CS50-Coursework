import emoji


def main():
    x = input("Input: ")
    print(emoji.emojize(f"Output: {x}", language = 'alias'))


main()
