def main():

    while True:
        try:
            fraction_i = input("Fraction: ")
            upper, lower = fraction_i.strip().split("/")
            upper = int(upper)
            lower = int(lower)
            percent = (upper / lower) * 100
            percent = round(percent, 0)
            percent = int(percent)
            if upper < 0 or lower < 0 or upper > lower:
                raise ValueError
            break
        except (ValueError, ZeroDivisionError):
            pass

    if percent <= 1:
        print("E")
    elif percent >= 99:
        print("F")
    else:
        print(f"{percent}%")











main()
