import sys

def main():
    input_tw = input("Input: ")
    output = shorten(input_tw)
    print(output)

def shorten(word):
    output = []
    if isinstance(word, str):
        for t in word:
            output.append(t)
            if t == "a" or t == "e" or t == "i" or t== "o" or t == "u":
                output.remove(t)
            if t == "A" or t == "E" or t == "I" or t== "O" or t == "U":
                output.remove(t)
        return "".join(output)
    else:
        sys.exit("Input not a word")









if __name__ == "__main__":
    main()
