from pyfiglet import Figlet
import random
import sys

figlet = Figlet()

def main():
    f = 0
    x = figlet.getFonts()
    if len(sys.argv) == 3:
        if sys.argv[1] == "-f" or sys.argv[1] == "--font":
            if sys.argv[1] == "-f" or sys.argv[1] == "--font":
                if not sys.argv[2] in x:
                    sys.exit("Invalid Usage")
        else:
            sys.exit("Invalid Usage")
    elif len(sys.argv) == 1:
        pass
    else:
        sys.exit("Invalid Usage")

    inp = input("Input: ")
    try:
        if len(sys.argv) == 1 or len(sys.argv) == 3:
            if len(sys.argv) == 3:
                    f = sys.argv[2]
                    figlet.setFont(font = f)
                    print(figlet.renderText(inp))
            elif len(sys.argv) == 1:
                f = random.choice(x)
                figlet.setFont(font = f)
                print(figlet.renderText(inp))
    except IndexError:
        pass
    except ValueError:
        sys.exit("Invalid Usage")

main()
