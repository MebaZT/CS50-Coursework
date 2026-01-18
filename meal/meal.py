def main():
    time_i = input("What time is it? ")
    time_i = time_i.strip()
    if time_i.endswith("a.m") or time_i.endswith("p.m"):
        time_hm, zone = time_i.split(" ")
        hour, minute = time_hm.split(":")
        hour = hour.strip()
        hour = float(hour)
        minute = float(minute)
        minute = minute / 60
        minute = round(minute, 2)
        meal_tell12(hour, minute, zone)
    elif not time_i.endswith("a.m") or time_i.endswith("p.m"):
        time_i = convert(time_i)
        meal_tell24(time_i)
    else:
        print("")


def meal_tell24(time):
    if 7 <= time <= 8:
        print("breakfast time")
    if 12 <= time <= 13:
        print("lunch time")
    if 18 <= time <= 19:
        print("dinner time")


def meal_tell12(hours, minutes, zone):
    time = hours + minutes
    if 7 <= time <= 8 and zone == "a.m":
        print("breakfast time")
    if 12 <= time < 13 and zone == "a.m":
        print("lunch time")
    if time == 1 and zone == "p.m":
        print("lunch time")
    if 6 <= time <= 7 and zone == "p.m":
        print("dinner time")


def convert(time):
    hours, minutes = time.split(":")
    hours = hours.strip()
    hours = float(hours)
    minutes = float(minutes)
    minutes = minutes / 60
    minutes = round(minutes, 2)
    time = hours + minutes
    return time


if __name__ == "__main__":
    main()
