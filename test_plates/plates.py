def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if starts_with_letter(s) and word_limit(s) and num_check(s) and string_check(s):
        return True
    else:
        return False

def starts_with_letter(s):
    s = s[:2]
    if s.isalpha():
        return True

def word_limit(s):
    if 2 <= len(s) <= 6:
        return True

def num_check(s):
    status = True
    for position, num in enumerate(s):
        if num.isdigit():
            if status == True and num == "0":
                return False
            status = False
            for n in s[position:]:
                if n.isalpha():
                    return False
    return True

def string_check(s):
    check_4 = False
    for i in s:
        if i.isdigit() or i.isalpha():
            check_4 = True
        else:
            return False
    if check_4 == True:
        return True

if __name__ == "__main__":
    main()
