import random

def main():
    level = "empty"
    num = "empty"
    while True:
        try:
            level = input("Level: ")
            level = int(level)
            if level <= 0:
                raise ValueError("Invalid number")
            num = random.randint(1, level)
            if isinstance(level, int):
                break
        except ValueError:
            pass
    while True:
        try:
            guess = input("Guess: ")
            guess = int(guess)
            if guess > num:
                print("Too large!")
            elif guess <= 0:
                raise ValueError
            elif guess < num:
                print("Too small!")
            elif guess == num:
                print("Just right!")
                break
        except ValueError:
            pass





main()
