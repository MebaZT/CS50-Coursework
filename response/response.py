from validator_collection import checkers

def main():
    email_i = input("What's your email address? ").strip()
    if checkers.is_email(email_i):
        print("Valid")
    else:
        print("Invalid")


if __name__ == "__main__":
    main()
