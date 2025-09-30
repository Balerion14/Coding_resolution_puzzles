import sys
import math
import copy

MAX_VALUE = 9999
MIN_VALUE = -9999

def init_data() -> list:
    """Init data"""
    list_value = []
    n = int(input())
    for i in input().split():
        v = int(i)
        list_value.append(v)
    return list_value

def detect_downtrend(list_stocks: list) -> list:
    """Move on each stocks time and calculate diff between peak and each value stocks (linear search)"""
    peak = 0
    list_loss = []
    for i in list_stocks:
        if i > peak:
            peak = i
        loss = i - peak
        list_loss.append(loss)
    return list_loss

def worst_loss(list_downtrend: list) -> int:
    """Get min loss (inchangé logiquement, micro-optimisé)"""
    min_ = MAX_VALUE
    for loss in list_downtrend:
        if loss < min_:
            min_ = loss
    return min_

        

# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)

list_stocks = init_data()
#print("---init bdd ----", file=sys.stderr, flush=True)
#print(list_stocks, file=sys.stderr, flush=True)
#print("-----------", file=sys.stderr, flush=True)
list_downtrend = detect_downtrend(list_stocks)
#print("---downtrend ----", file=sys.stderr, flush=True)
#print(list_downtrend, file=sys.stderr, flush=True)
min_ = worst_loss(list_downtrend)
print(min_)# pb opti

