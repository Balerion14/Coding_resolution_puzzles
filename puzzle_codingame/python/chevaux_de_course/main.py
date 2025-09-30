import sys
import math


def find_min_threshod(list_horse : list):
    min_threshold = 99999
    for index, i in enumerate(list_horse[:-1]):
        if (abs(list_horse[index+1] - i)) < min_threshold:
            min_threshold = abs(list_horse[index+1] - i)
    return min_threshold

def init_data():
    n = int(input())
    list_power = []
    for i in range(n):
        pi = int(input())
        list_power.append(pi)
        print(pi, file=sys.stderr, flush=True)
    return sorted(list_power)

# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)

list_power = init_data()
print(find_min_threshod(list_power))

