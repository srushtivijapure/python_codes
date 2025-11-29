import calendar

year = int(input("Enter the year: "))
month = int(input("Enter the month (1-12): "))

print("\nCalendar for {}-{}:\n".format(year, month))
print(calendar.month(year, month))
