import csv
import sys

def main():
    if len(sys.argv) == 2:
        if sys.argv[1].endswith(".py"):
            lines = num_lines(sys.argv[1])
            if lines != None:
                print(lines)
        else:
            sys.exit("Not a Python file")
    elif len(sys.argv) == 1:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")


def num_lines(file):
    try:
        with open(file, "r") as f:
            correct_lines = []
            lines = f.readlines()
            for line in lines:
                if line.strip() == "" or line.strip().startswith("# "):
                    pass
                else:
                    correct_lines.append(line)
            return len(correct_lines)
    except FileNotFoundError:
        sys.exit("File does not exist")



if __name__ == "__main__":
    main()
