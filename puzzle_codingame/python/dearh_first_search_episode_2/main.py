import sys
import math
from collections import deque
import random

class Node:
    def __init__(self, index_ : int, list_node_index_parent_ : list, list_node_index_child_ : list):
        self.index = index_
        self.list_node_index_parent = list_node_index_parent_
        self.list_node_index_child = list_node_index_child_
    
    def __repr__(self):
        # ce qui apparaît avec print()
        return f"Node {self.index}"


class Graph:
    def __init__(self, number_of_node_ : int, number_of_edge_ : int, number_of_gateway_ : int, list_of_edge_ : list, list_index_gateway_ : list):
        self.number_of_node = number_of_node_
        self.number_of_edge = number_of_edge_
        self.number_of_gateway = number_of_gateway_
        self.list_of_edge = list_of_edge_
        self.list_index_gateway = list_index_gateway_
        self.init_and_build_graph()
    
    def search_all_node_parent_and_neightbord(self):
        list_parent = [(i, nodes[0] if i != nodes[0] else nodes[1]) for i in range(self.number_of_node) for nodes in self.list_of_edge if i in nodes]
        list_child = [(i, nodes[0] if i != nodes[0] else nodes[1]) for i in range(self.number_of_node) for nodes in self.list_of_edge if i in nodes]
        return list_parent, list_child
    
    def get_node_parent_and_neightbord(self, index_ : int, is_parent : bool = True) -> list:
        list_all_node_type = self.search_all_node_parent_and_neightbord()

        if is_parent:
            return [parent_index for (index, parent_index) in list_all_node_type[0] if index == index_]
        else:
            return [child_index for (index, child_index) in list_all_node_type[1] if index == index_]
        
    def init_and_build_graph(self):
        self.struct_graph = []
        self.list_node = []

        for (node_1, node_2) in self.list_of_edge:
            if not any(i.index == node_1 for i in self.list_node):
                node_one = Node(node_1, self.get_node_parent_and_neightbord(node_1), self.get_node_parent_and_neightbord(node_1, False))
                self.list_node.append(node_one)
            else:
                node_one = [i for i in self.list_node if i.index == node_1][0]

            if not any(i.index == node_2 for i in self.list_node):
                node_two = Node(node_2, self.get_node_parent_and_neightbord(node_2), self.get_node_parent_and_neightbord(node_2, False))
                self.list_node.append(node_two)
            else:
                node_two = [i for i in self.list_node if i.index == node_2][0]

            self.struct_graph.append((node_one, node_two))
    
    def get_node(self, index_ : int):
        return [i for i in self.list_node if i.index == index_]
    
    def search_shortest_way(self, start_index : int, end_index : int) -> list:
        """Algo BFS(Breadth-First Search)"""
        # init
        queue = deque()
        node_start = self.get_node(start_index)
        queue.append((node_start[0],))
        list_node_visited = []
        list_node_visited.append(start_index)

        # loop algo
        print("----start algo---", file=sys.stderr, flush=True)
        while queue:
            way = queue.popleft()
            if way[-1].index == end_index:
                return way
            childs = way[-1].list_node_index_child
            #print("childs", file=sys.stderr, flush=True)
            #print(childs, file=sys.stderr, flush=True)
            for i in childs:
                if i != end_index and i in self.list_index_gateway:
                    continue
                if i not in list_node_visited:
                    queue.append((*[t for index, t in enumerate(way) if index != len(way)], self.get_node(i)[0]))
                    list_node_visited.append(i)
            #print("queue", file=sys.stderr, flush=True)
            #print(queue, file=sys.stderr, flush=True)
            #print("visited", file=sys.stderr, flush=True)
            #print(list_node_visited, file=sys.stderr, flush=True)
    
    def verif_virus_is_near_gateway(self, position_virus : int) -> bool:
        node_position = self.get_node(position_virus)[0]
        return any(True if i in self.list_index_gateway else False for i in node_position.list_node_index_child)
    
    def find_best_shortest_way(self, position_virus : int, is_update = True, custom_list_target = None) -> tuple:
        """Find best shortest between postion virus and all the gatway available"""
        if custom_list_target:
            target = custom_list_target
        else:
            target = self.list_index_gateway
        # get shortest path
        list_way = []
        for i in target:
            print("----start/debut----", file=sys.stderr, flush=True)
            print(f"{position_virus}/{i}", file=sys.stderr, flush=True)
            way_found = self.search_shortest_way(position_virus, i)
            if way_found:
                list_way.append(way_found)
        
        # shortest path
        print("----list way found----", file=sys.stderr, flush=True)
        print(list_way, file=sys.stderr, flush=True)
        nearest_way = min(list_way, key=len)
        print("----min way found----", file=sys.stderr, flush=True)
        print(nearest_way, file=sys.stderr, flush=True)

        #update graph
        if is_update:
            self.update_struct_graph(nearest_way[-2].index, nearest_way[-1].index)

        return (nearest_way[-2].index, nearest_way[-1].index)

    def find_connexe_node_with__several_gateways(self):
        """Find all the nodes that are direct connection with several gateway"""
        self.list_connexe_node = [] # [node_index, [all index of gateway connected]]
        node_filter = set()
        for i in self.list_index_gateway:
            node = self.get_node(i)[0]
            for j in node.list_node_index_child:
                node_filter.add(j)
        for i in node_filter:
            node = self.get_node(i)[0]
            list_gateway = [i for i in node.list_node_index_child if i in self.list_index_gateway]
            if len(list_gateway) > 1:
                self.list_connexe_node.append([i, list_gateway])
    
    def evaluate_path(self, list_index_step : list) -> float:
        """Evaluate and give a mark on the difficulty of the path"""
        marks = 0
        print(f"node=={list_index_step}", file=sys.stderr, flush=True)
        compteur_free = 0
        for i in list_index_step:
            free = True
            list_node_index = i.list_node_index_child
            print(f"voisin {i.index}=={list_node_index}", file=sys.stderr, flush=True)
            for j in list_node_index:
                if j in self.list_index_gateway:
                    print(f"gayteway list : {self.list_index_gateway}/{j}", file=sys.stderr, flush=True)
                    marks += 1
                    free = False      
            if free:
                compteur_free += 3
        if compteur_free != 0:
            marks -= compteur_free
        print(f"note=={marks}", file=sys.stderr, flush=True)            
        return marks

    def choice_best_action(self, position_virus : int) -> tuple:
        """Heuristic to choice the best action to do in the actual state of the game"""
        # verif if virus is not very near of the gateway
        print("----//////CHOICE ACTION///////----", file=sys.stderr, flush=True)
        if self.verif_virus_is_near_gateway(position_virus):
            print("----!!!!!SHORT WAY!!!!!----", file=sys.stderr, flush=True)
            return self.find_best_shortest_way(position_virus)
        elif self.list_connexe_node:
            print("----!!!!!CONNEX!!!!!----", file=sys.stderr, flush=True)
            print(f"[---{self.list_connexe_node}----]", file=sys.stderr, flush=True)
            postion_shortest = self.find_best_shortest_way(position_virus, is_update=False, custom_list_target=None)
            print(f"[postion short---{postion_shortest}----]", file=sys.stderr, flush=True)
            if any(postion_shortest[1] in i[1] for i in self.list_connexe_node):
                print(f"[go-------]", file=sys.stderr, flush=True)
                for i in self.list_connexe_node:
                    if i[0] == postion_shortest[0]:
                        random_choice = random.choice(i[1])
                        print(f"[---{i[0]}/{random_choice}----]", file=sys.stderr, flush=True)
                        self.update_struct_graph(i[0], random_choice)
                        return (i[0], random_choice)
                for i in self.list_connexe_node:
                    if postion_shortest[1] in i[1]:
                        random_choice = random.choice(i[1])
                        print(f"[---{i[0]}/{random_choice}----]", file=sys.stderr, flush=True)
                        self.update_struct_graph(i[0], random_choice)
                        return (i[0], random_choice)
            else:
                max_node = max([(i[0], i[1]) for i in self.list_connexe_node], key=lambda x: len(x[1]))
                all_max = [x for x in self.list_connexe_node if len(x[1]) == len(max_node[1])]
                if len(all_max) > 1:
                    print("----!!!!!look!!!!!----", file=sys.stderr, flush=True)
                    best_target = max([(i[0], self.evaluate_path(self.search_shortest_way(position_virus, i[0]))) for i in all_max], key=lambda x: x[1])
                    print("----!!!!!look!!!!!----", file=sys.stderr, flush=True)
                else:
                    best_target = max_node
                for i in self.list_connexe_node:
                    if i[0] == best_target[0]:
                        random_choice = random.choice(i[1])
                        print(f"[---{i[0]}/{random_choice}----]", file=sys.stderr, flush=True)
                        self.update_struct_graph(i[0], random_choice)
                        return (i[0], random_choice)
        else:
            print("----!!!!!SHORT WAY!!!!!----", file=sys.stderr, flush=True)
            return self.find_best_shortest_way(position_virus)
    
    def update_struct_graph(self, index_start : int, index_end : int):
        self.number_of_edge = self.number_of_edge - 1
        for i in self.list_of_edge:
            if i[0] == index_start and i[-1] == index_end:
                self.list_of_edge.remove((index_start, index_end))
                break
        node_start, node_end = self.get_node(index_start)[0], self.get_node(index_end)[0]
        node_start.list_node_index_child.remove(index_end)
        node_end.list_node_index_child.remove(index_start)
        if not node_end.list_node_index_child:
            self.list_node.remove(node_end)
            self.list_index_gateway.remove(index_end)
        for i in self.list_connexe_node:
            if i[0] == index_start:
                i[1].remove(index_end)
                if len(i[1]) < 2:
                    self.list_connexe_node.remove(i)
                break


def init_data() -> tuple:
    """Init data to build graph"""
    list_of_edge = []
    list_index_gateway = []
    # n: the total number of nodes in the level, including the gateways
    # l: the number of links
    # e: the number of exit gateways
    n, l, e = [int(i) for i in input().split()]
    for i in range(l):
        # n1: N1 and N2 defines a link between these nodes
        n1, n2 = [int(j) for j in input().split()]
        list_of_edge.append((n1, n2))
    for i in range(e):
        ei = int(input())  # the index of a gateway node
        list_index_gateway.append(ei)
    return n, l, e, list_of_edge, list_index_gateway


output = init_data()
print("----init data---", file=sys.stderr, flush=True)
print(output, file=sys.stderr, flush=True)
graph_1 = Graph(*output)
graph_1.find_connexe_node_with__several_gateways()
"""print("----init graph---", file=sys.stderr, flush=True)
print(graph_1.struct_graph, file=sys.stderr, flush=True)
print(graph_1.list_node, file=sys.stderr, flush=True)"""
# game loop
while True:
    si = int(input())  # The index of the node on which the Bobnet agent is positioned this turn
    start_index, end_index = graph_1.choice_best_action(si)
    print(f"{start_index} {end_index}") #ok
    # cool passed
""" Doc bfs algo search shortest path in graph
Graphe d’exemple
A — B — D
|   |
C — E — F


Sommets : A, B, C, D, E, F

Arêtes (toutes coûtent 1)

Objectif : trouver le plus court chemin de A → F

Étapes de BFS
Initialisation

On a une file (queue) pour explorer par “niveaux”.

On met [A] dedans (chemin qui commence en A).

Visités = {A} (on marque A comme vu).

Étape 1

On prend dans la file : [A]

Dernier nœud = A

Ses voisins : B, C

On ajoute dans la file :

[A, B]

[A, C]

File = [[A,B], [A,C]]

Visités = {A, B, C}

Étape 2

On prend dans la file : [A, B]

Dernier nœud = B

Voisins de B : A, D, E

A déjà visité → on l’ignore

D et E pas encore visités → on ajoute :

[A, B, D]

[A, B, E]

File = [[A,C], [A,B,D], [A,B,E]]

Visités = {A, B, C, D, E}

Étape 3

On prend dans la file : [A, C]

Dernier nœud = C

Voisins de C : A, E

A déjà visité, E déjà visité → rien à ajouter

File = [[A,B,D], [A,B,E]]

Étape 4

On prend : [A, B, D]

Dernier nœud = D

Voisins de D : B, F

B déjà visité

F pas encore visité → on ajoute [A, B, D, F]

File = [[A,B,E], [A,B,D,F]]

Visités = {A, B, C, D, E, F}

Étape 5

On prend : [A, B, E]

Dernier nœud = E

Voisins : B, C, F

Tous sauf F déjà visités

Mais F est déjà dans les visités (ajouté à l’étape précédente)
→ rien à faire

File = [[A,B,D,F]]

Étape 6

On prend : [A, B, D, F]

Dernier nœud = F

🎉 C’est la destination !

On s’arrête.

Résultat

Plus court chemin trouvé : A → B → D → F

Longueur : 3 arêtes

👉 Résumé :
BFS explore par couches (d’abord tous les chemins de longueur 1, puis de longueur 2, etc.).
Donc la première fois qu’il atteint la destination, c’est forcément le plus court chemin."""
    

