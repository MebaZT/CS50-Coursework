import random


def main():
    level = get_level()
    rounds = 10
    score = 0
    for r in range(rounds):
        trys = 1
        answer = "empty"
        x = generate_integer(level)
        y = generate_integer(level)
        x, y = int(x), int(y)
        try:
            answer = input(f"{x} + {y} = ")
            answer = int(answer)
        except ValueError:
            pass
        result = x + y
        if answer == result:
            trys = 1
            score = score + 1
            continue
        elif not answer == result:
            answer = -1
            while True:
                try:
                    if answer == result:
                        score = score + 1
                        break
                    elif trys == 3:
                        print(result)
                        break
                    print("EEE")
                    trys = trys + 1
                    answer = "empty"
                    while True:
                        answer = input(f"{x} + {y} = ")
                        answer = int(answer)
                        break
                except ValueError:
                    pass
    print(f"Score: {score}")


def get_level():
    while True:
        try:
            level = input("Level: ")
            level = int(level)
            if level <= 0:
                raise ValueError
        except ValueError:
            pass
        if level == 1 or level == 2 or level == 3:
            return level


def generate_integer(level):
    if level == 1:
        num = random.randint(0, 9)
        return num
    elif level == 2:
        num = random.randint(10, 99)
        return num
    elif level == 3:
        num = random.randint(100, 999)
        return num
    return num


if __name__ == "__main__":
    main()
