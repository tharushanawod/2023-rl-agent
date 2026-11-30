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
    (1, 2, 3, 6),
    (6, 8, 10)
)

service = evaluate_service(
    graph,
    state,
    demand
)

travel = calculate_travel_time(
    graph,
    service["assignment"],
    service["frequencies"]
)

print("\n--- Network Evaluation ---")

print("Direct:", service["assignment"]["direct"])
print("Transfer:", service["assignment"]["transfer"])
print("Unmet:", service["assignment"]["unmet"])

print("Fleet:", service["total_fleet"])

print("Waiting time:", round(travel["waiting"], 2))
print("In-vehicle time:", round(travel["in_vehicle"], 2))
print("Transfer time:", round(travel["transfer"], 2))
print("Total travel time:", round(travel["total"], 2))
print("Average travel time:", round(travel["average"], 2))