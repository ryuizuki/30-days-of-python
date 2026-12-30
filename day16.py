# ex 1
from datetime import datetime
now = datetime.now()
print(now)

# ex 2 
t = now.strftime("%m/%d/%Y, %H:%M:%S")
print("time: ", t)

# ex 3
date_string = "5 December, 2019"
today = datetime(2019, 12, 5)
print("Today is ", today)

# ex 4
from datetime import timedelta, date

today = date(year=2026, month=12, day=24)
new_year = date(year=2027, month=1, day=1)
time_left_for_newyear = new_year - today
print(time_left_for_newyear)

# ex 5
past = date(year=1970, month =1, day=1)
time_past = today - past
print(time_past)

# ex 6
# we can use the datetime module for the calendar, alarms, etc
