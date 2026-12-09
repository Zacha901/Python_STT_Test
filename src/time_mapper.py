from datetime import datetime
from enum import Enum

present = datetime.now()

class Months(Enum):
    JANUARY = 1
    FEBRUARY = 2
    MARCH = 3
    APRIL = 4
    MAY = 5
    JUNE = 6
    JULY = 7
    AUGUST = 8
    SEPTEMBER = 9
    OCTOBER = 10
    NOVEMBER = 11
    DECEMBER = 12





#print("Current Time Stats: " + present)

hour = present.hour
hour = hour - 12 if hour > 12  else hour

print(f"Year: {present.year}\nMonth: {Months(present.month).name}\nDay: {present.day}")
print(f"Hour: {hour}\nMinutes: {present.minute}")