import csv
import networkx as nx
from route_state import (
    initial_state,
    start_route,
    add_stop,
    get_current_route,
    get_current_stop,
    get_route_count,
    get_completed_routes,
    get_covered_stops
)
from actions import (
    get_available_actions,
    apply_action
)


def load_road_network(file_path):
    graph = nx.Graph()

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            from_stop = int(row["from_stop"])
            to_stop = int(row["to_stop"])
            travel_time = float(row["travel_time"])

            graph.add_edge(
                from_stop,
                to_stop,
                travel_time=travel_time
            )

    return graph


graph = load_road_network("data/mandl_links.csv")


def load_demand_matrix(file_path):
    demand = {}

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            origin = int(row["stop"])

            for destination in range(1, 16):
                passengers = int(row[str(destination)])

                demand[(origin, destination)] = passengers

    return demand

demand = load_demand_matrix("data/mandl_od_matrix.csv")


# print("\n--- State Representation Test ---")

# state = initial_state()

# print("Initial state:", state)

# state = start_route(state, 1)
# print("Start route:", state)

# state = add_stop(state, 2)
# print("Add stop 2:", state)

# state = add_stop(state, 3)
# print("Add stop 3:", state)

# state = add_stop(state, 6)
# print("Add stop 6:", state)

# state = start_route(state, 5)
# print("Start second route:", state)

# state = add_stop(state, 4)
# print("Add stop 4:", state)

# state = add_stop(state, 12)
# print("Add stop 12:", state)

# print("\n--- Network Information ---")

# print("Current route:", get_current_route(state))
# print("Current stop:", get_current_stop(state))
# print("Number of routes:", get_route_count(state))
# print("Completed routes:", get_completed_routes(state))
# print("Covered stops:", sorted(get_covered_stops(state)))

state = ()
done = False

selected_actions = [
    ("NEW_ROUTE", 1),
    ("ADD", 2),
    ("ADD", 3),
    ("ADD", 6),
    ("NEW_ROUTE", 5),
    ("ADD", 4),
    ("ADD", 12),
    ("END", None)
]

for action in selected_actions:

    state, done = apply_action(
        graph,
        state,
        action
    )

    print("Action:", action)
    print("State:", state)
    print("Done:", done)
    print()

    if done:
        break

print("Final network:", state)