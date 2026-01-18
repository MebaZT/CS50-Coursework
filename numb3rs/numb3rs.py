import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    if ip_adress := re.search(r"^([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})$", ip):
        ip_adress_1, ip_adress_2, ip_adress_3, ip_adress_4 = ip_adress.groups()
        if (ip_adress_1.startswith("0") and len(ip_adress_1) > 1)  or \
            (ip_adress_2.startswith("0") and len(ip_adress_2) > 1) or \
             (ip_adress_3.startswith("0") and len(ip_adress_3) > 1) or \
               (ip_adress_4.startswith("0") and len(ip_adress_4) > 1):
            return False
        ip_adress_1, ip_adress_2, ip_adress_3, ip_adress_4 = int(ip_adress_1), int(ip_adress_2), int(ip_adress_3), int(ip_adress_4)
        if ip_adress_1 <= 255 and ip_adress_2 <= 255 and ip_adress_3 <= 255 and ip_adress_4 <= 255:
            return True
        else:
            return False
    else:
        return False




if __name__ == "__main__":
    main()

