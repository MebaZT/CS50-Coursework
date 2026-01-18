import re
import sys


def main():
    print(convert(input("Hours: ").strip()))


def convert(s):
    if matches := re.search(
        r"^([0-9]{1,2}):?([0-9]{2})? ((?:A|P)M) to ([0-9]{1,2}):?([0-9]{2})? ((?:A|P)M)$",
        s,
    ):
        input_time = matches.groups()
        hour_1, min_1, hour_2, min_2 = (
            input_time[0],
            input_time[1],
            input_time[3],
            input_time[4],
        )
        zone_1, zone_2 = input_time[2], input_time[5]
        if min_1 == None:
            min_1 = 0
        if min_2 == None:
            min_2 = 0
        hour_1 = int(hour_1)
        hour_2 = int(hour_2)
        min_1 = int(min_1)
        min_2 = int(min_2)
        if min_1 >= 60 or min_1 < 0:
            raise ValueError("Invalid minutes")
        if min_2 >= 60 or min_2 < 0:
            raise ValueError("Invalid minutes")
        if hour_1 > 12 or hour_2 > 12:
            raise ValueError("Invalid hour")
        if hour_1 < 0 or hour_2 < 0:
            raise ValueError("Invalid hour")
        if hour_1 == 0 or hour_2 == 0 :
            raise ValueError
        if zone_1 == "PM":
            hour_1 = hour_1 + 12
        if zone_2 == "PM":
            hour_2 = hour_2 + 12
        if hour_1 == 12 and zone_1 == "AM":
            hour_1 = 00
        if hour_1 == 24 and zone_1 == "PM":
            hour_1 == 12
        if hour_2 == 12 and zone_2 == "AM":
            hour_2 = 00
        if hour_2 == 24 and zone_2 == "PM":
            hour_2 = 12
        return f"{hour_1:02}:{min_1:02} to {hour_2:02}:{min_2:02}"
    else:
        raise ValueError("Incorrect Format")




if __name__ == "__main__":
    main()
