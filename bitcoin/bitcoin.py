import sys
import requests

def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")
    elif len(sys.argv) == 2:
        try:
            multiplier = sys.argv[1]
            multiplier = float(multiplier)
            info = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=154e919c7773912dcc5ec47c57c1d5ddadaa73ce802268c33d571b795d9dcdb8")
            infos = info.json()
            price = infos["data"]["priceUsd"]
            price = float(price)
            total = price * multiplier
            total = round(total, 4)
            print(f"${total:,}")
        except ValueError:
            sys.exit("Command-line argument is not a number")
        except (requests.RequestException, requests.HTTPError):
            sys.exit("Unable to request the information")











main()
