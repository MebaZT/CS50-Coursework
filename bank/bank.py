def main():
    input_g = input("Greeting: ")

    if input_g.lower().strip().startswith("hello"):
        print("$0")
    elif input_g.lower().strip().startswith("h"):
        print("$20")
    else:
        print("$100")


main()
