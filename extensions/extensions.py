def main():
    input_e = input("File name: ")

    if input_e.lower().strip().endswith(".gif"):
        print("image/gif")
    elif input_e.lower().strip().endswith(".jpg") or input_e.lower().strip().endswith(".jpeg"):
        print("image/jpeg")
    elif input_e.lower().strip().endswith(".png"):
        print("image/png")
    elif input_e.lower().strip().endswith(".pdf"):
        print("application/pdf")
    elif input_e.lower().strip().endswith(".txt"):
        print("text/plain")
    elif input_e.lower().strip().endswith(".zip"):
        print("application/zip")
    else:
        print("application/octet-stream")


main()
