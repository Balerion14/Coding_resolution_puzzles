import sys
import math


# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)

def build_pyramid(max_ : int, list_pyramid : list):
    if max_ <= 0:
        return list_pyramid
    nb_use = list_pyramid[-1] - 1
    if nb_use > max_ or nb_use == 0:
        return list_pyramid
    else:
        list_pyramid.append(nb_use)
        return build_pyramid(max_ - nb_use, list_pyramid)

def verif_integrity_pyramid(struct_pyramid : list):
    verif = True
    for index, elem in enumerate(struct_pyramid):
        if index == len(struct_pyramid) - 1:
            if elem != 1:
                verif = False
        elif struct_pyramid[index + 1] != elem - 1:
            verif = False
    return verif

def build_output(struct_: list):
    compteur = 0
    motif = [' *** ', ' * * ', ' * * ', '*****']
    espace = "   "
    len_ = len(struct_) - 1
    for i in struct_[::-1]:
        line1 = ""
        line2 = ""
        line3 = ""
        line4 = ""
        for j in range(i):
            line1 += (espace * len_ if j == 0 else "") + " " + motif[0] + (("  ") * len_ if j == i - 1 else "")
            line2 += (espace * len_ if j == 0 else "") + " " + motif[1] + (("  ") * len_ if j == i - 1 else "")
            line3 += (espace * len_ if j == 0 else "") + " " + motif[2] + (("  ") * len_ if j == i - 1 else "")
            line4 += (espace * len_ if j == 0 else "") + " " + motif[3] + (("  ") * len_ if j == i - 1 else "")
        len_ -= 1
        print(line1)
        print(line2)
        print(line3)
        print(line4)





# init game
n = int(input())
print(n, file=sys.stderr, flush=True)

# loop game
max_ = n
while True:
    list_pyramid = [max_]
    build_pyramid(n - list_pyramid[-1], list_pyramid)
    result = verif_integrity_pyramid(list_pyramid)
    #print(list_pyramid, file=sys.stderr, flush=True)
    #print(result, file=sys.stderr, flush=True)
    if result:
        break
    max_ -= 1
    #print(build_pyramid(n - list_pyramid[-1], list_pyramid), file=sys.stderr, flush=True)
    #print(verif_integrity_pyramid(list_pyramid), file=sys.stderr, flush=True)
build_output(list_pyramid)









