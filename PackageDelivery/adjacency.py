#import networkx as nx
#import matplotlib.pyplot as plt
#import math

# Adjacency dictionary: node -> {neighbor: [distance, angle compared to main node}
adjlist = {
    "ST": {"A":  [39.5, 90]},                                                          # START
    "WP": {"C":  [39.5, 180]},                                                         # White package
    "RP": {"R":  [98.0, 0]},                                                           # Red package
    "W1": {"B":  [31.5, 270]},                                                         # White 1
    "W2": {"F":  [32.5, 180],},                                                        # White 2
    "W3": {"G":  [11.5, 180]},                                                         # White 3
    "W4": {"O":  [28.5, 180]},                                                         # White 4
    "W5": {"N":  [52.0, 0]},                                                           # White 5
    "R1": {"D":  [33.5, 180]},                                                         # Red 1
    "R2": {"H":  [32.5, 270]},                                                         # Red 2
    "R3": {"I":  [33.0, 0]},                                                           # Red 3
    "R4": {"P":  [54.5, 0]},                                                           # Red 4
    "R5": {"N":  [88.5, 90]},                                                          # Red 5
    "A":  {"B":  [35.0, 0],   "M":  [54.0, 90],  "ST":[39.5, 270]},                    # A
    "B":  {"C":  [34.0, 0],   "W1": [31.5, 270], "A": [35.0, 180]},                    # B
    "C":  {"WP": [39.5, 0],   "D":  [85.5, 90],  "B": [34.0, 180]},                    # C
    "D":  {"R1": [33.5, 0],   "E":  [29.0, 90],  "C": [85.5, 270]},                    # D
    "E":  {"F":  [45.0, 90],  "L":  [74.0, 180], "D": [29.0, 270]},                    # E
    "F":  {"W2": [32.5, 0],   "fg1":[32.0, 90],  "E": [45.0, 270]},                    # F
    "fg1":{"F":  [32.0, 270], "fg2":[82.0, 45]},                                       # fg1 - mellem F og G
    "fg2":{"fg1":[82.0, 225], "G":  [19.0, 90]},                                       # fg2 - mellem F og G
    "G":  {"W3": [11.5, 0],   "gh1":[88.0, 90],  "J": [85.5, 180], "fg2":[19.0, 270]}, # G
    "gh1":{"G":  [88.0, 270], "H":  [44.5, 180]},                                      # gh1 - mellem G og H
    "H":  {"gh1":[44.5, 0],   "R2": [32.5, 270], "I": [148.0,180]},                    # H
    "I":  {"H":  [148.0, 90], "R3": [33.0, 180], "S": [48.0, 270]},                    # I
    "K":  {"J":  [59.0, 0],   "L":  [136.0, 270],"Q": [29.0, 180]},                    # K
    "J":  {"G":  [85.5, 0],   "S":  [88.0, 90],  "K": [59.0, 270]},                    # J
    "L":  {"E":  [74.0, 0],   "K":  [136.0, 90], "M": [55.0, 270]},                    # L
    "M":  {"L":  [55.0, 90],  "N":  [74.5, 180], "A": [54.0, 270]},                    # M
    "N":  {"M":  [74.5, 0],   "O":  [71.5, 90],  "W5":[52.0, 180], "R5": [88.5, 270]}, # N
    "O":  {"W4": [28.5, 0],   "P":  [73.0, 90],  "N": [71.5, 270]},                    # O
    "P":  {"Q":  [77.0, 45],  "R4": [54.5, 180], "O": [73.0, 270]},                    # P
    "Q":  {"K":  [29.0, 0],   "R":  [29.0, 135], "P": [77.0, 225]},                    # Q
    "R":  {"S":  [29.0, 90],  "RP": [98.0, 180], "Q": [29.0, 270]},                    # R
    "S":  {"J":  [88.0, 45],  "I":  [48.0, 135], "R": [29.0, 225]}                     # S
}
### Lille kommentar til denne del: ###
# Punkterne mellem F, G og H er muligvis ikke nødvendige for selve algoritmen vi skal designe.
# Med vores sensorer vil robotten ikke kun "se" at der er noder ved fg1, fg2 og gh1, de er nemlig ikke "intersections".
# Vejen drejer bare, der ikke nogen nye muligheder til at skifte vej, det er dette der definere en node, at der er nye muligheder og veje.
# Jeg brugte dem kun nu, til at gøre grafen der tegnes pænere. 
# Vi er bare nødt til sikre os at vores linefollowing system kan dreje skarpt uden at miste linjen (90 grader).

### Undirected graph based on adjecency list
# using networkx to make the visal graph and matplotlib to draw it
"""
G = nx.Graph()
for node, neighbours in adjlist.items():
    for nb, (dist, ang) in neighbours.items():
        G.add_edge(node, nb, weight=dist)

# pos list for each node based on geogebra graph
#  these coordinates are not needed for the algorithm they are only for the graph drawing
#  visual distance on the graph does not exactly represent the edgeweights
nodepos = {
    "ST" : (0, 0),
    "A"  : (0, 39.5),
    "B"  : (35, 39.5),
    "C"  : (69, 39.5),
    "WP" : (108.5, 39.5),
    "W1" : (35, 71),
    "D"  : (69, 125),
    "R1" : (102.5, 125),
    "E"  : (69, 154),
    "F"  : (69, 199),
    "W2" : (101.5, 199),
    "M"  : (0, 93.5),
    "L"  : (0, 154),
    "K"  : (0, 284.5),
    "N"  : (-74.5, 93.5),
    "W5" : (-126.5, 93.5),
    "R5" : (-74.5, 5.5),
    "O"  : (-74.5, 165),
    "W4" : (-46, 165),
    "P"  : (-74.5, 238),
    "R4" : (-129, 238),
    "Q"  : (-21.34, 291.16),
    "R"  : (-37.5, 322),
    "RP" : (-135.5, 322),
    "J"  : (37.5, 322),
    "G"  : (123, 322),
    "W3" : (134.5, 322),
    "S"  : (-25.743, 349.268),
    "I"  : (-53.982, 388.76),
    "R3" : (-86.98, 388.76),
    "H"  : (78.5, 411),
    "R2" : (78.5, 378.5),
    "fg1": (69, 231),
    "fg2": (123, 303),
    "gh1": (123, 411)
}

def draw_graph():
    # tegner noderne på deres givne koordinater fra nodepos og laver edges mellem dem
    nx.draw(
        G, 
        nodepos, 
        with_labels=True, 
        node_color="lightgreen", 
        node_size=400
        )

    # tegner labels på alle edges der fortæller om weight / længden
    nx.draw_networkx_edge_labels(
        G, 
        nodepos, 
        # henter weight / længde værdierne fra "adjlist"
        edge_labels=nx.get_edge_attributes(G, "weight"))

    # opsæter akserne på grafen
    plt.axis("equal")
    # åbner et seperat vindue med selve grafen
    plt.show()

    
    """