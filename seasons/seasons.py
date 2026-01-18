from datetime import date
import re
import sys
import inflect

p = inflect.engine()


def main():
    try:
        hours = change(input("Date of Birth: ").strip())
        hours = p.number_to_words(hours)
        hours = hours.replace(" and", "")
        print(f"{hours.capitalize()} minutes")
    except ValueError:
        sys.exit("Invalid date")

def change(date_i):
    if date_r := re.search(r"^(?P<year_i>\d{4})(?:-)(?P<month_i>\d{2})(?:-)(?P<day_i>\d{2})$", date_i):
        year = int(date_r.group("year_i"))
        month = int(date_r.group("month_i"))
        day = int(date_r.group("day_i"))
        today = date.today()
        date_i = date(year, month, day)
        difference = today - date_i
        difference = difference.days
        if  today < date_i:
            raise ValueError
        return difference*1440
    else:
        raise ValueError

if __name__ == "__main__":
    main()

