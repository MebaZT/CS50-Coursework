input = input()

def main(input):
    input = convert(input)
    print(input)


def convert(input_c):
    #Changes :) to 🙂
    input_c = str.replace(input_c, ":)", "🙂")

    #Changes :( to 🙁
    input_c= str.replace(input_c, ":(", "🙁")

    return input_c



main(input)
