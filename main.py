import csv
import networkx as nx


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

print("Number of stops:", graph.number_of_nodes())
print("Number of links:", graph.number_of_edges())
print("Neighbors of stop 6:", sorted(graph.neighbors(6)))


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

print("Total demand:", sum(demand.values()))
print("Demand from 6 to 10:", demand[(6, 10)])
print("Demand from 1 to 2:", demand[(1, 2)])