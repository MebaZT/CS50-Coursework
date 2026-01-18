def main():
    is_there_letter = False
    months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
    ]

    while True:
        try:
            mdy = input("Date: ")
            mdy = mdy.strip()
            for i in mdy:
                if i.isalpha():
                    is_there_letter = True
            if is_there_letter == True:
                day, year = mdy.split(", ")
                month, day = day.split(" ")
                day = int(day)
                if month in months and 1 <= day <= 31:
                    month = months.index(month) + 1
                    print(f"{year}-{month:02}-{day:02}")
                    break
            elif is_there_letter == False:
                m, d, y = mdy.split("/")
                m, d = int(m), int(d)
                if 1 <= d <= 31 and 1 <= m <= 12:
                    print(f"{y}-{m:02}-{d:02}")
                    break
            else:
                raise ValueError

        except ValueError:
            pass












main()
