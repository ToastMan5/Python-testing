import math
import string
time1 = float(input("Enter current time in s: "))
time2 = float(input("Enter current time in s: "))
numplate = input("Enter numplate: ")
distance = 1
diff_time = math.fabs(time2-time1)
print(f"Speed is {distance/(diff_time/3200)}mph")
bad = 0
if numplate[0] not in string.ascii_uppercase:
    bad += 1
if numplate[1] not in string.ascii_uppercase:
    bad += 1
for i in range(2,7):
    if numplate[i] not in string.digits:
        bad += 1
if bad == 0: print("Good")
elif bad != 0: print("Bad")

