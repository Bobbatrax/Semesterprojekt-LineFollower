import adjacency as adj, dijkstra as dpa
import time

# konstants
PCAP = 10 # package capacity, how many packages can the robot hold at once
PICKUP = ["RP", "WP"]
DROPOFF_RED = ["R1", "R2", "R3", "R4", "R5"]
DROPOFF_WHITE = ["W1", "W2", "W3", "W4", "W5"]
MUST_VISIT = ["ST"] + PICKUP + DROPOFF_RED + DROPOFF_WHITE # all key locations

# computing all distances and all routes from each key node (to save computing time later)
key_routes = {} # dict of routes
key_route_dists = {} # dict of distances

for start in MUST_VISIT:    # for every start node
    for end in MUST_VISIT:  # paired with every end node
        if start == end:
            key_routes[start, end] = [start]
            key_route_dists[start, end] = 0
            continue        
        # find the shortest path and dist
        key_route_dists[start, end], key_routes[start, end] = dpa.dijkstra(adj.adjlist, start, end)

# search variables
shortest_dist = float("inf") # the shortest total dist found so far (of a full route)
shortest_dist_route = [] # the route in question ^
calls = 0
last = time.time()

# logic behind the recursive search function
""" 
The algorithm has 4 options to choose from at every step in the process:
 1. Pick up a red package
 2. Pick up a white package
 3. drop off a red package to a red package delivery node
 4. drop off a white package to a white package delivery node
it cannot drop off a package if it has no packages
it cannot pick up a package if there are no more packages left to pick up
The algorithm simply begins from the START node and tries every possible combination of choises
saving the fastest route found so far with every new attempt, it does this until it has exausted all options
and the fastest possible route is found, by way of bruteforcing.
"""

# recursive search function
def search(cur_pos, w_left, r_left, w_carry, r_carry, w_undlvrd, r_undlvrd, cur_dist, cur_route):
    global shortest_dist, shortest_dist_route, calls, last
    calls += 1
    if calls % 10_000_000 == 0:
        print(calls, shortest_dist, round(time.time() - last, 1), "s")

    if cur_dist >= shortest_dist:
        return

    if not w_undlvrd and not r_undlvrd:
        dist = cur_dist + key_route_dists[cur_pos, "ST"]
        if dist < shortest_dist:
            shortest_dist = dist
            shortest_dist_route = cur_route
        return

    # does the robot have room to pick up more packages?
    has_room = w_carry + r_carry < PCAP

    ### Pick up can only happen if there is room and there are white spots left to deliver, otherwise it would be pointless
    # option 1: pick up a white package 
    if w_left and has_room:
        search("WP", w_left-1, r_left, w_carry+1, r_carry, w_undlvrd, r_undlvrd, 
               cur_dist + key_route_dists[cur_pos, "WP"], cur_route + ["WP"])

    # option 2: pick up a red package
    if r_left and has_room:
        search("RP", w_left, r_left-1, w_carry, r_carry+1, w_undlvrd, r_undlvrd,
               cur_dist + key_route_dists[cur_pos, "RP"], cur_route + ["RP"])

    ### Drop off can only happen if the robot is carrying packages    
    # option 3: drop off a white package
    if w_carry:
        for node in w_undlvrd:
            leftover = [n for n in w_undlvrd if n != node]
            search(node, w_left, r_left, w_carry-1, r_carry, leftover, r_undlvrd,
                   cur_dist + key_route_dists[cur_pos, node], cur_route + [node])
            
    # option 4: drop off a white package
    if r_carry:
        for node in r_undlvrd:
            leftover = [n for n in r_undlvrd if n != node]
            search(node, w_left, r_left, w_carry, r_carry-1, w_undlvrd, leftover,
                   cur_dist + key_route_dists[cur_pos, node], cur_route + [node])

"""
### find the route from the search
# first save the timestamp before running the function
t = time.time()
search("ST", 5, 5, 0, 0, DROPOFF_WHITE, DROPOFF_RED, 0, [])
# then print how long it took to find the best route
elapsed = (time.time() - t)
print(elapsed, "Seconds", "or", elapsed / 60, "Minutes")

# build the final route with all the nodes inbetween the key nodes 
# (shortest_dist_route is a list only of key nodes)
route = ["ST"] 
cur = "ST" 

for node in shortest_dist_route:
    route += key_routes[cur, node][1:]   # [1:] is a technique called slicing, it returns the list but without the first element
    cur = node                           # we do this to avoid start- and end-nodes overlapping in the final list
route += key_routes[cur, "ST"][1:]       # then we add the path from end to start again
print(route)
"""
# with 10 package capacity
fastest_route_10 = ['ST', 'A', 'B', 'C', 'WP', 'C', 'B', 'W1', 'B', 'A', 'M', 'L', 
                 'K', 'Q', 'R', 'RP', 'R', 'S', 'I', 'R3', 'I', 'H', 'R2', 'H', 
                 'gh1', 'G', 'W3', 'G', 'fg2', 'fg1', 'F', 'W2', 'F', 'E', 'D', 
                 'R1', 'D', 'E', 'L', 'K', 'Q', 'P', 'R4', 'P', 'O', 'W4', 'O', 
                 'N', 'W5', 'N', 'R5', 'N', 'M', 'A', 'ST']


