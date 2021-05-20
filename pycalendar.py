import calendar

year = 2020

obj = calendar.Calendar()

list(calendar.day_abbr)
['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
 
# iterating with itermonthdays

for month in range(1, 13):
    dates = []
    days_print = {}
    for day in obj.itermonthdays4(year, month):
        print(day)
        dates.append(day)
    for day_name in dates:
        days_print[day_name[2]] = (calendar.day_abbr[day_name[3]])
    
    print(days_print)