import sys

def main():
    fraction_i = input("Fraction: ")
    percent = convert(fraction_i)
    if isinstance(percent, int):
        print(gauge(percent))
    else:
        sys.exit()

def convert(fraction):
    upper, lower = fraction.strip().split("/")
    upper, lower = upper.strip(""), lower.strip("")
    upper, lower = int(upper), int(lower)
    if lower == 0:
        raise ZeroDivisionError
    if upper < 0 or lower < 0 or upper > lower:
        raise ValueError
    percent = (upper / lower) * 100
    percent = round(percent, 0)
    percent = int(percent)
    return percent


def gauge(percentage):
    if percentage <= 1:
        return("E")
    elif percentage >= 99:
        return("F")
    else:
        return(f"{percentage}%")









if __name__ == "__main__":
    main()
