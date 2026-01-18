import sys

def main():
    input_g = input("Greeting: ")
    greeting = value(input_g)
    print(f"${greeting}")

def value(greeting):
    if isinstance(greeting, str):
        if greeting.lower().strip().startswith("hello"):
            return 0
        elif greeting.lower().strip().startswith("h"):
            return 20
        else:
            return 100
    else:
        sys.exit("Input not a word")

if __name__ == "__main__":
    main()
