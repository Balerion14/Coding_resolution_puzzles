import sys
import math

def debug(message : str):
    print(message, file=sys.stderr, flush=True)

def min_value(list_):
    min_ = list_[0]
    for i in list_[1::]:
        first = str(min_)
        second = str(i)
        if ("-" in first and not "-" in second) or ("-" in second and not "-" in first):
            if "-" in first and first.split("-")[1] == second:
                min_ = second
                continue
            elif "-" in second and second.split("-")[1] == first:
                min_ = first
                continue
        first = first.split("-")[1] if "-" in first else first
        second = second.split("-")[1] if "-" in second else second
        debug(f"1: {first}")
        debug(f"2: {second}")
        if int(first) > int(second):
            min_ = i
        debug(f"3: {min_}")
    return min_


n = int(input())  # the number of temperatures to analyse
list_temp = []
for i in input().split():
    # t: a temperature expressed as an integer ranging from -273 to 5526
    t = int(i)
    list_temp.append(t)
debug(list_temp)
   

# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)
if n == 0:
    print("0")
else:
    min_ = min_value(list_temp) 
    print(min_)


