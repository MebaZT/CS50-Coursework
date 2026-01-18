def main():
    change = 50

    while change > 0:
        print(f"Amount Due: {change}")
        cost = input("Insert Coin: ")
        cost = int(cost)
        if cost == 50 or cost == 25 or cost == 10 or cost == 5:
            change = change - cost

    print(f"Change Owed: {-change}")











main()
