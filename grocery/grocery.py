def main():
    grocerys = {}
    count = 1
    g = []
    while True:
        try:
            grocery = input("")
            grocery = grocery.upper()
            if grocery in grocerys:
                grocerys[grocery] = grocerys[grocery] + 1
            else:
                grocerys[grocery] = count
            g = sorted(grocerys.keys())
        except KeyError:
            pass
        except EOFError:
            print(end = "\n")
            for i in g:
                print(f"{grocerys[i]} {i}")
            break












main()
