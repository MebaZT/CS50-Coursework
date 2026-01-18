import csv
import sys
from tabulate import tabulate

def main():
    if len(sys.argv) == 2:
        if sys.argv[1].endswith(".csv"):
            table = tablize(sys.argv[1])
            print(tabulate(table, headers="keys", tablefmt="grid"))
        else:
            sys.exit("Not a CSV file")
    elif len(sys.argv) == 1:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

def tablize(file):
    try:
        table = []
        with open(file, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                table.append(row)
            return table

    except FileNotFoundError:
        sys.exit("File does not exist")

main()
