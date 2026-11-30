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
from frequency_setting import (
    calculate_link_loads,
    calculate_frequencies,
    calculate_fleet,
    evaluate_service
)
from travel_time import calculate_travel_time
from reward import (
    calculate_reward,
    evaluate_network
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

from actions import (
    get_available_actions,
    apply_action
)

state = ((1, 2, 3, 6),)

actions = get_available_actions(
    graph,
    state
)

for action in actions:

    if action[0] != "ADD":
        continue

    new_state, done = apply_action(
        graph,
        state,
        action
    )

    result = evaluate_network(
        graph,
        new_state,
        demand
    )

    print("Action:", action)
    print("New state:", new_state)
    print("Served:", result["served"])
    print("Fleet:", result["fleet"])
    print(f"Reward: {result['reward']:.10f}")
    print()