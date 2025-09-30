import sys
import math
import numpy as np 

RAYON_EARTH = 6371

def get_infos(defib : str):
    """Split chain in 2 list of list
        - first list -> info general
        - last list -> coord longitude and lattitude
    """
    list_inf = [i for i in defib.split(";")]
    return [list_inf[0:4], list_inf[4:6]]

def normalize_decimal(decimal : str):
    """Replace , with . in decimal number"""
    return ".".join(str(decimal).split(","))

def convert_degres_to_radian(degres : float):
    """Convert degres to radians"""
    return (degres*(np.pi/180))

def compute_dist(coord_pepole_lo : float, coord_people_la : float, longitude : float, lattitude : float):
    """Calculate distance between to point in km"""
    coord_pepole_lo, coord_people_la, longitude, lattitude = convert_degres_to_radian(coord_pepole_lo), convert_degres_to_radian(coord_people_la), convert_degres_to_radian(longitude), convert_degres_to_radian(lattitude)
    x = (longitude - coord_pepole_lo)*np.cos((coord_people_la+lattitude)/2)
    y = (lattitude - coord_people_la)
    return np.sqrt(x**2 + y**2) * RAYON_EARTH

def search_min_dist(list_dist : list):
    """Search min dist in list of distance"""
    min_dist = list_dist[0]
    index_min = 0
    for index, i in enumerate(list_dist):
        if i < min_dist:
            min_dist = i
            index_min = index
    return min_dist, index_min

lon = input()
lat = input()
n = int(input())
list_dist = []
nom_defebrilateur = []
for i in range(n):
    defib = input()
    print(f"Information origin ville : {defib}", file=sys.stderr, flush=True)
    informations = get_infos(defib)
    print(f"Information pos depart : {lon}/{lat}", file=sys.stderr, flush=True)
    print(f"Information ville get : {informations}", file=sys.stderr, flush=True)
    A = float(normalize_decimal(lon))
    B = float(normalize_decimal(lat))
    C = float(normalize_decimal(informations[-1][0]))
    D = float(normalize_decimal(informations[-1][1]))
    print(f"A : {A}", file=sys.stderr, flush=True)
    print(f"B : {B}", file=sys.stderr, flush=True)
    print(f"C : {C}", file=sys.stderr, flush=True)
    print(f"D : {D}", file=sys.stderr, flush=True)
    list_dist.append(compute_dist(A, B, C, D))
    nom_defebrilateur.append(informations[0][1])
print(f"List distance : {list_dist}", file=sys.stderr, flush=True)
min_dist, index_min = search_min_dist(list_dist)
print(f"min distance : {min_dist}", file=sys.stderr, flush=True)

# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)

print(nom_defebrilateur[index_min])

