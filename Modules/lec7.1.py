# QUE-1
import datetime
now = datetime.datetime.now()
print("Current Date & Time:", now)
print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)
print("Hour:", now.hour)
print("Minute:", now.minute)
print("Second:", now.second)

# QUE-2
import time
current_time = time.ctime()
seconds = time.time()
print("Current Time:", current_time)
print("Seconds since Epoch:", seconds)

# QUE-3
from datetime import datetime
now = datetime.now()
print("DD-MM-YYYY:", now.strftime("%d-%m-%Y"))
print("MM/DD/YYYY:", now.strftime("%m/%d/%Y"))
print("12-Hour Format:", now.strftime("%I:%M:%S %p"))
print("24-Hour Format:", now.strftime("%H:%M:%S"))

# QUE-4
from datetime import datetime, timedelta
date1 = datetime(2024, 1, 1)
date2 = datetime(2024, 12, 31)
difference = date2 - date1
print("Days Between:", difference.days)
today = datetime.now()
new_date = today + timedelta(days=7)
print("Current Date:", today.date())
print("After 7 Days:", new_date.date())

# QUE-5
from datetime import datetime
date_string = "2024-01-01"
date_object = datetime.strptime(date_string, "%Y-%m-%d")
print("Datetime Object:", date_object)
formatted = date_object.strftime("%Y-%m-%d %H:%M:%S")
print("Formatted String:", formatted)

# QUE-6
import time
def display():
    total = 0
    for i in range(1000000):
        total += i
start = time.time()
display()
end = time.time()
print("Execution Time:", end - start, "seconds")

# QUE-7
from datetime import datetime, timezone
utc_time = datetime.now(timezone.utc)
local_time = datetime.now()
print("UTC Time :", utc_time)
print("Local Time:", local_time)

# QUE-8
import time
input("Press Enter to Start Stopwatch...")
start = time.time()
input("Press Enter to Stop Stopwatch...")
end = time.time()
print("Elapsed Time:", round(end - start, 2), "seconds")

# QUE-9
import time
seconds = int(input("Enter number of seconds: "))
while seconds:
    print("Remaining:", seconds, "seconds")
    time.sleep(1)
    seconds -= 1
print("Time's Up!")

# QUE-10
from datetime import datetime
year = int(input("Enter Year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a Leap Year")
else:
    print(year, "is not a Leap Year")

# QUE-11
from datetime import datetime
date = input("Enter Date (YYYY-MM-DD): ")
day = datetime.strptime(date, "%Y-%m-%d")
print("Day:", day.strftime("%A"))

# QUE-12
import time
seconds = int(input("Enter reminder time in seconds: "))
message = input("Enter reminder message: ")
print("Reminder set...")
time.sleep(seconds)
print("\nReminder:", message)