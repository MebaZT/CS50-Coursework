def main():
    input_e = input("Expression: ")
    x, y, z = input_e.split(" ")
    x = float(x)
    z = float(z)

    if y == "/" and z == 0:
        print("Invalid expression")
    elif y == "+":
        result = x + z
    elif y == "-":
        result = x - z
    elif y == "*":
        result = x * z
    elif y == "/":
        result = x / z
    else:
        print("Put a proper form of expression.")

    result = round(result, 1)
    print(result)


main()
