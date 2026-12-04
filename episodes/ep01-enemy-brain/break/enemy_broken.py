"""Episode 1: a game enemy's brain is a state machine.

A guard walks a patrol route on a grid. If it sees you, it chases.
If it loses you, it searches where it last saw you, then gives up and patrols again.
"""

SIGHT = 3          # how far the guard can see, in grid steps
SEARCH_TICKS = 3   # how long the guard looks around before giving up
ROUTE = [(1, 1), (6, 1), (6, 5), (1, 5)]  # the patrol route: a square


# [start:graph]
# Each state and the states it can move to: a directed graph.
GRAPH = {
    "patrol": ["chase", "caught"],
    "chase": ["search", "caught"],
    "search": ["chase", "patrol", "caught"],
    "caught": [],
}
# [end:graph]


# [start:helpers]
def distance(a, b):
    """Grid steps from a to b (no diagonals): |dx| + |dy|."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def step_toward(pos, target):
    """Move one grid step toward target: first left/right, then up/down."""
    x, y = pos
    tx, ty = target
    if x != tx:
        x += 1 if tx > x else -1
    elif y != ty:
        y += 1 if ty > y else -1
    return (x, y)


def can_see(g):
    return distance(g["pos"], g["player"]) <= SIGHT
# [end:helpers]


# [start:states]
def patrol(g):
    if can_see(g):
        g["last_seen"] = g["player"]  # spotted! remember where
        return "chase"
    target = g["route"][g["next"]]
    g["pos"] = step_toward(g["pos"], target)
    if g["pos"] == target:
        g["next"] = (g["next"] + 1) % len(g["route"])
    return "patrol"


def chase(g):
    if not can_see(g):
        g["timer"] = SEARCH_TICKS
        return "search"
    g["last_seen"] = g["player"]
    g["pos"] = step_toward(g["pos"], g["player"])
    return "caught" if g["pos"] == g["player"] else "chase"


def search(g):
    if can_see(g):
        g["last_seen"] = g["player"]
        return "chase"
    if g["pos"] != g["last_seen"]:
        g["pos"] = step_toward(g["pos"], g["last_seen"])
        return "search"
    # BUG: the guard forgot to count down, so it never gives up
    return "patrol" if g["timer"] <= 0 else "search"


BRAIN = {"patrol": patrol, "chase": chase, "search": search}
# [end:states]


# [start:loop]
def run(player_path, start=(1, 1), brain=BRAIN):
    """Play one game: player_path is where the player stands on each tick."""
    g = {"pos": start, "route": list(ROUTE), "next": 1, "player": None,
         "last_seen": None, "timer": 0, "log": []}
    state = "patrol"
    for tick, player in enumerate(player_path, start=1):
        g["player"] = player
        if g["pos"] == player:
            state = "caught"
        else:
            state = brain[state](g)
        g["log"].append(f"tick {tick:2}: {state:<6} guard {g['pos']}  player {player}")
        if state == "caught":
            break
    return state, g
# [end:loop]


# [start:reach]
def reachable(graph, start):
    """Every state you can get to from start (breadth-first search)."""
    seen, queue = {start}, [start]
    while queue:
        node = queue.pop(0)
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen
# [end:reach]


# The player's moves for the demo: sneak in, get spotted, sprint away,
# wait while the guard searches, then get careless.
DEMO_PATH = (
    [(9, 4)] * 3            # far away, watching
    + [(8, 3), (7, 3), (6, 3)]   # sneak closer... spotted!
    + [(8, 3), (9, 2), (9, 0)]   # sprint away (two steps a tick)
    + [(9, 0)] * 8           # hide in the corner while the guard searches
    + [(8, 0), (7, 0), (6, 0)] + [(5, 0)] * 10  # careless: stands still
)


if __name__ == "__main__":
    final, game = run(DEMO_PATH)
    print("\n".join(game["log"]))
    print(f"result: {final}")
