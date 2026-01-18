import csv
import sys

def main():
    if len(sys.argv) == 3:
        if sys.argv[1].endswith(".csv"):
            separate_names(sys.argv[1], sys.argv[2])
        else:
            sys.exit("Not a CSV file")
    elif len(sys.argv) <= 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

def separate_names(file, output):
    try:
        with open(file, "r") as f, open(output, "w") as output_f:
            reader = csv.DictReader(f)
            print(reader)
            writer = csv.DictWriter(output_f, fieldnames=["first", "last", "house"])
            writer.writeheader()
            for row in reader: 
                last_n, first_n = row["name"].split(", ")
                first_n, last_n = first_n.strip(""), last_n.strip("")
                writer.writerow({
                        "first": first_n,
                        "last": last_n,
                        "house": row["house"]
                    })
    except FileNotFoundError:
        sys.exit(f"Could not read {sys.argv[1]}")

if __name__ == "__main__":
    main()
