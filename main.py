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
from passenger_assignment import (
    route_segment,
    segment_time,
    assign_passengers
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

state = (
    (9, 15, 8, 6, 3, 2, 4, 12),
    (2, 5, 4, 6, 8, 10, 14, 13, 11, 12),
    (9, 15, 7, 10, 8, 6, 4, 12, 11, 13),
    (1, 2, 3, 6, 8, 15, 7, 10, 11, 12)
)

result = assign_passengers(
    graph,
    state,
    demand
)

print("Direct:", result["direct"])
print("Transfer:", result["transfer"])
print("Unmet:", result["unmet"])