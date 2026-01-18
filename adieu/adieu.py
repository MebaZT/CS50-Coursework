import inflect

p = inflect.engine()

def main():
    names = []
    while True:
        try:
            n_i = input("Name: ")
            names.append(n_i)
        except EOFError:
            break

    x = p.join(names)
    print(f"\nAdieu, adieu, to {x}")







main()
