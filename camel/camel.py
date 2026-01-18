def main():
    input_c = input("camelCase: ")
    camel = []
    input_c = input_c.strip()


    for i in input_c:
        if i.istitle():
            i = f"_{i.lower()}"
        camel.append(i)

    print(f"snake_case: {"".join(camel)}")








main()
