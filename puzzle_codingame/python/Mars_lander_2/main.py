import sys

GRAV = 3.711
MAX_VSPEED_LANDING = 40
MAX_HSPEED_LANDING = 20
MAX_POWER = 4
MAX_ANGLE = 90
DANGER_LANDING_ANGLE = 30
FAST_LANDING_ANGLE = 45
WARNING_HEIGT = 0
compteur = 0

def identify_safe_zone(surface_n : int):
    start_target_x, start_target_y, end_target_x, higtest_y, y_safe_zone, safe_find = 0, 0, 0, 0, 0, False
    list_height = [0,0]
    for i in range(surface_n):
        # land_x: X coordinate of a surface point. (0 to 6999)
        # land_y: Y coordinate of a surface point. By linking all the points together in a sequential fashion, you form the surface of Mars.
        land_x, land_y = [int(j) for j in input().split()]
        print(f"land x/land y : {land_x}/{land_y}", file=sys.stderr, flush=True)
        if i != 0 and start_target_y == land_y:
            end_target_x = land_x
            y_safe_zone = land_y
            safe_find = True
        if not safe_find:
            start_target_x, start_target_y = land_x, land_y  
        if land_y >= higtest_y:
            higtest_y = land_y
            list_height[0] = land_x
            list_height[1] = land_y
    return start_target_x, end_target_x, y_safe_zone, higtest_y, list_height

def identify_located_shutle(x_shutle,y_shutle, start_safe_zone, end_safe_zone, height):
    if x_shutle < start_safe_zone:
        return -1 # left so -rotate
    elif x_shutle > end_safe_zone:
        return 1 # right so + rotate
    else:
        return 0 # safe zone

def manage_move_until_safe_zone(x_shutle,y_shutle, start_safe_zone, 
                                            end_safe_zone, height, higtest_y,
                                            h_speed, v_speed, fuel, 
                                            rotate, power, list_height):
    global compteur
    new_rotate, new_power = 0, MAX_POWER
    state = identify_located_shutle(x_shutle,y_shutle, start_safe_zone, end_safe_zone, height)
    print(f"-----state: {state}", file=sys.stderr, flush=True)
    if state != 0:
        penality = True if (y_shutle - higtest_y) < -500 else False
        penality_2 = True if (y_shutle - higtest_y) >= 500 else False
        print(f"--trop bas: {penality}", file=sys.stderr, flush=True)
        print(f"--trop haut: {penality_2}", file=sys.stderr, flush=True)
        if state == -1:
            passed = True if x > list_height[0] or end_safe_zone < list_height[0] else False
            if (not penality and not penality_2) or passed:
                print(f"reduction vitesse:", file=sys.stderr, flush=True)
                if h_speed < 40:
                    #new_power = 3 
                    new_rotate = DANGER_LANDING_ANGLE * state
                    print(f"1 new angle: {new_rotate}", file=sys.stderr, flush=True)
                    print(f"1 puissance: {new_power}", file=sys.stderr, flush=True)
                elif h_speed >= 40:
                    #new_power = 3
                    new_rotate = -(DANGER_LANDING_ANGLE * state)
                    print(f"2 new angle: {new_rotate}", file=sys.stderr, flush=True)
                    print(f"2 puissance: {new_power}", file=sys.stderr, flush=True)
            elif penality and not penality_2:
                print(f"remonter!:", file=sys.stderr, flush=True)
                new_rotate = (WARNING_HEIGT * state)
                print(f"new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"puissance: {new_power}", file=sys.stderr, flush=True)
            elif not penality and penality_2:
                print(f"descendre!:", file=sys.stderr, flush=True)
                new_rotate = (WARNING_HEIGT * state)
                new_power = 3
                print(f"new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"puissance: {new_power}", file=sys.stderr, flush=True)
        else:
            print(f" test :x: {x}", file=sys.stderr, flush=True)
            print(f"test:list_height[0]: {list_height[0]}", file=sys.stderr, flush=True)
            print(f"test:end_safe_zone: {end_safe_zone}", file=sys.stderr, flush=True)
            passed = True if x < list_height[0] or end_safe_zone > list_height[0]  else False
            #passed = False
            if (not penality and not penality_2) or passed:
                print(f"reduction vitesse:", file=sys.stderr, flush=True)
                if h_speed >= -20:
                    new_rotate = DANGER_LANDING_ANGLE * state
                    print(f"new angle: {new_rotate}", file=sys.stderr, flush=True)
                    print(f"puissance: {new_power}", file=sys.stderr, flush=True)
                elif h_speed < -20:
                    new_rotate = -(DANGER_LANDING_ANGLE * state)
                    print(f"new angle: {new_rotate}", file=sys.stderr, flush=True)
                    print(f"puissance: {new_power}", file=sys.stderr, flush=True)
            elif penality and not penality_2:
                print(f"remonter!:", file=sys.stderr, flush=True)
                new_rotate = (WARNING_HEIGT * state)
                print(f"new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"puissance: {new_power}", file=sys.stderr, flush=True)
            elif not penality and penality_2:
                print(f"descendre!:", file=sys.stderr, flush=True)
                new_rotate = (WARNING_HEIGT * state)
                new_power = 3
                print(f"new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"puissance: {new_power}", file=sys.stderr, flush=True)
    else:
        print(f"zone safe atteint:", file=sys.stderr, flush=True)
        if start_safe_zone + 100 < x_shutle < end_safe_zone - 100:
            compteur =1
            print(f"centre atteint:", file=sys.stderr, flush=True)
        """Voir comment faire pour probelme de hauter sur les cas ou montagne sont basse de base
        car ja iun syteme qui permet d activer des process si on est trop ou trop bas et ca nique certain cas"""
        # voir commetn faire car quand  jarrive pour la premer fois dans la zone, quand j aproche d un
        # bord ca rebondit mal car use ma h speed pour dire ma rotation pour aller dans sens contraire
        # et rester dans zone mais la ca marche pas pour la forst time
        detect_side = (abs(start_safe_zone - x_shutle) <= 400 or (abs(end_safe_zone - x_shutle) <= 400 and compteur == 1))
        stop_distance_sol = True if (y_shutle - height) < 200 else False
        print(f"etat detect side: {detect_side}", file=sys.stderr, flush=True)
        print(f"dist minaml atteint: {stop_distance_sol}", file=sys.stderr, flush=True)
        if detect_side and not stop_distance_sol and (h_speed > 20 or h_speed < - 20):
            print(f"detect mur:", file=sys.stderr, flush=True)
            if h_speed < 0: 
                new_rotate = FAST_LANDING_ANGLE * -1
                print(f"1 new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"1 puissance: {new_power}", file=sys.stderr, flush=True)
            else:
                new_rotate = FAST_LANDING_ANGLE * +1
                print(f"2 new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"2 puissance: {new_power}", file=sys.stderr, flush=True)
        elif h_speed > 10 or h_speed < - 10:
            print(f"vitesse h:", file=sys.stderr, flush=True)
            if h_speed < 0: 
                new_rotate = FAST_LANDING_ANGLE * -1
                print(f"1 new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"1 puissance: {new_power}", file=sys.stderr, flush=True)
            else:
                new_rotate = FAST_LANDING_ANGLE * +1
                print(f"2 new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"2 puissance: {new_power}", file=sys.stderr, flush=True)
        else:
            print(f"descente entame: {new_rotate}", file=sys.stderr, flush=True)
            if v_speed <= -25: 
                new_rotate = 0
                new_power = power + 1 if power < 4 else power
                print(f"1 new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"1 puissance: {new_power}", file=sys.stderr, flush=True)
            else:
                new_rotate = 0
                new_power = power - 1 if power > 0 else power
                print(f"2 new_rotate: {new_rotate}", file=sys.stderr, flush=True)
                print(f"2 puissance: {new_power}", file=sys.stderr, flush=True)
    return new_rotate, new_power





#load
surface_n = int(input())  # the number of points used to draw the surface of Mars.
start_target_x, end_target_x, y_safe_zone, higtest_y, list_height = identify_safe_zone(surface_n)
#print(f"info field : {information_field}", file=sys.stderr, flush=True)
situtation = True
while True:
    # h_speed: the horizontal speed (in m/s), can be negative.
    # v_speed: the vertical speed (in m/s), can be negative.
    # fuel: the quantity of remaining fuel in liters.
    # rotate: the rotation angle in degrees (-90 to 90).
    # power: the thrust power (0 to 4).
    x, y, h_speed, v_speed, fuel, rotate, power = [int(i) for i in input().split()]
    distance_safe_zone = abs(x-end_target_x)
    distance_height = abs(x-list_height[0])
    passed = True if abs(x-list_height[0]) > 500 and distance_safe_zone < distance_height  else False
    new_rotate, new_power = manage_move_until_safe_zone(x,y, start_target_x, end_target_x, y_safe_zone, higtest_y, h_speed, v_speed, fuel, rotate, power, list_height)
    print(f"--compteur: {compteur}", file=sys.stderr, flush=True)
    

  
    # Write an action using print
    # To debug: print("Debug messages...", file=sys.stderr, flush=True)


    # rotate power. rotate is the desired rotation angle. power is the desired thrust power.
    print(f"{new_rotate} {new_power}")

