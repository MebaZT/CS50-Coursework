def main():
    input_tw = input("Input: ")
    output = []

    for t in input_tw:
        output.append(t)
        if t == "a" or t == "e" or t == "i" or t== "o" or t == "u":
            output.remove(t)
        if t == "A" or t == "E" or t == "I" or t== "O" or t == "U":
            output.remove(t)

    print("".join(output))









main()
