import sys
import math
import numpy as np

def init_grid(light_x, light_y, initial_tx, initial_ty):
    map_ = np.zeros((40,18), dtype=int)
    map_[initial_tx, initial_ty] = 1
    map_[light_x, light_y] = 2
    return map_

def get_neighbord_case_direction(x:int, y:int, mp):
    height, width = mp.shape
    if y < 0 or y >= width or x < 0 or x >= height:
        print(height, file=sys.stderr, flush=True)
        print(width, file=sys.stderr, flush=True)
        print(x, file=sys.stderr, flush=True)
        print(y, file=sys.stderr, flush=True)
        return -1
    direction = {}
    # Déplacements possibles : (dy, dx)
    moves = {
        "N":  (-1,  0),
        "S":  ( 1,  0),
        "E":  ( 0,  1),
        "W":  ( 0, -1),
        "NE": (-1,  1),
        "NW": (-1, -1),
        "SE": ( 1,  1),
        "SW": ( 1, -1),
    }

    for dir_name, (dy, dx) in moves.items():
        new_y = y + dy
        new_x = x + dx

        if 0 <= new_y < width and 0 <= new_x < height:
            direction[dir_name] = (new_x, new_y)
        else:
            direction[dir_name] = (-1,-1)

    return direction

"""A stars : heuristique admisible :Tchebychev"""
def find_best_path_to_target_from_start(x_s, y_s, mp, x_t, y_t):
    open_list = []
    close_list = []
    history = {}

    #init first cell
    h = max(abs(x_t - x_s), abs(y_t - y_s))
    g = 0
    f = g + h
    history[(x_s, y_s)] = [g, (x_s,y_s), h, f, (x_s, y_s)]
    open_list.append(history[(x_s, y_s)])

    while True:
        if not open_list:
            break

        current = min(open_list, key=lambda x : x[-2])
        if current[-1] == (x_t, y_t):
            break

        closed_set = set(node[-1] for node in close_list)
        neighbord = get_neighbord_case_direction(*current[-1], mp=mp)
        for key, (x,y) in neighbord.items():
            if (x, y) in closed_set or (x, y) == (-1, -1):
                continue
            g = current[0] + 1
            h = max(abs(x_t - x), abs(y_t - y))
            f = g + h

            if not any([True for i in open_list if i[-1] == (x,y)]):
                history[(x,y)] = [g, current[-1], h, f, (x,y)]
                open_list.append(history[(x,y)])
            else:
                index_find = [index for index, i in enumerate(open_list) if i[-1] == (x,y)]
                if open_list[index_find[0]][0] > g:
                    open_list[index_find[0]][0] = g
                    open_list[index_find[0]][1] = current[-1]
                    open_list[index_find[0]][2] = h
                    open_list[index_find[0]][3] = f
                    history[(x,y)] = [g, current[-1], h, f, (x,y)]
        open_list.remove(current)
        close_list.append(current)
    return history

# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.
# ---
# Hint: You can use the debug stream to print initialTX and initialTY, if Thor seems not follow your orders.

# light_x: the X position of the light of power
# light_y: the Y position of the light of power
# initial_tx: Thor's starting X position
# initial_ty: Thor's starting Y position
light_x, light_y, initial_tx, initial_ty = [int(i) for i in input().split()]
print(light_x, file=sys.stderr, flush=True)
print(light_y, file=sys.stderr, flush=True)

map_ = init_grid(light_x, light_y, initial_tx, initial_ty)
path = find_best_path_to_target_from_start(initial_tx, initial_ty, map_, light_x, light_y)

last = path[(light_x,light_y)]
best_path = []
best_path.append(last)
while True:
    if best_path[-1][-1] == (initial_tx, initial_ty):
        best_path.remove(best_path[-1])
        break
    last = path[(best_path[-1][1][0],best_path[-1][1][1])]
    best_path.append(last)

"""print(light_x, file=sys.stderr, flush=True)
print(light_y, file=sys.stderr, flush=True)
print(path["314"], file=sys.stderr, flush=True)"""
best_path.reverse()

# game loop
compteur = 0
x_depart, y_depart = initial_tx, initial_ty
while True:
    remaining_turns = int(input())  # The remaining amount of turns Thor can move. Do not remove this line.
    print(map_, file=sys.stderr, flush=True)
    """x, y = np.where(map_ == 1)
    print(f"{x}/{y}", file=sys.stderr, flush=True)
    print(get_neighbord_case_direction(x[0], y[0], map_), file=sys.stderr, flush=True)"""
    #print(path, file=sys.stderr, flush=True)

    # Write an action using print
    # To debug: print("Debug messages...", file=sys.stderr, flush=True)


    # A single line providing the move to be made: N NE E SE S SW W or NW
    if compteur < len(best_path):
        cells = get_neighbord_case_direction(x_depart, y_depart, map_)
        print(cells, file=sys.stderr, flush=True)
        print(best_path, file=sys.stderr, flush=True)
        for key, (x,y) in cells.items():
            print(x, file=sys.stderr, flush=True)
            print(y, file=sys.stderr, flush=True)
            if (x, y) == best_path[compteur][-1]:
                print(key, file=sys.stderr, flush=True)
                print(str(key))
                x_depart, y_depart = x, y
                break

    compteur +=1
