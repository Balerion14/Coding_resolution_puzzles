import sys
import math
import re

def init_(n : int, q: int):
    match_name = {}
    file_name = []
    for i in range(n):
        # ext: file extension
        # mt: MIME type.
        ext, mt = input().split()
        match_name[ext.lower()] = mt
    for i in range(q):
        fname = input()  # One file name per line.
        extention = fname.split(".")[-1].lower()
        if "." in fname and len(fname) <= 256 and re.fullmatch(r"[A-Za-z0-9.]+", fname) is not None and " " not in fname: #re.fullmatch(r"[A-Za-z0-9.]+", fname)
            extention = fname.split(".")[-1].lower()
            """if extention == "odt":
                print(f"nom file/ext : {fname}/{extention}", file=sys.stderr, flush=True)"""
            if len(extention) <= 10:
                file_name.append((fname, extention))
            else:
                file_name.append((fname, "UNKNOWN"))
                print(f"nom file/ext : {fname}/{extention}", file=sys.stderr, flush=True)
        elif " " in fname:
            file_name.append((fname, "UNKNOWN"))
            print(f"nom file/ext : {fname}/{extention}", file=sys.stderr, flush=True)
        else:
            file_name.append((fname, "UNKNOWN"))
            print(f"nom file/ext : {fname}/{extention}", file=sys.stderr, flush=True)
    return match_name, file_name

def find_match(match_name : dict, file_name : list[tuple]):
    good_match = []
    for i in file_name:
        type_norm = i[-1].lower()
        if type_norm in match_name:
            good_mime = match_name[type_norm]
        else:
            good_mime = "UNKNOWN"
        good_match.append(good_mime)
    return good_match

# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)
# For each of the Q filenames, display on a line the corresponding MIME type. If there is no corresponding type, then display UNKNOWN.

#init data
n = int(input())  # Number of elements which make up the association table.
q = int(input())  # Number Q of file names to be analyzed.
match_name, file_name = init_(n, q)
#print(f"table ref : {match_name}", file=sys.stderr, flush=True)
#print(f"nom file : {file_name}", file=sys.stderr, flush=True)

# search
list_answer = find_match(match_name, file_name)
for value in list_answer:
    print(value)

