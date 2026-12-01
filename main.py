import csv
import networkx as nx
from environment import TransitEnvironment
from random_agent import RandomAgent
from training import run_episode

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


from environment import TransitEnvironment
from q_learning_agent import ModifiedQLearningAgent
from training import train_q_agent


env = TransitEnvironment(
    graph,
    demand,
    max_stops=8,
    max_routes=8
)

agent = ModifiedQLearningAgent(seed=42)

history, best = train_q_agent(
    env,
    agent,
    num_episodes=300
)

total_steps = sum(
    result["steps"]
    for result in history
)


print("\n--- Best Network ---")

if best is not None:

    info = best["info"]

    for i, route in enumerate(best["state"], 1):

        print(f"Route {i}: {route}")

    print("Number of routes:", len(best["state"]))

    print("Direct passengers:", info["direct"])
    print("Transfer passengers:", info["transfer"])
    print("Unmet passengers:", info["unmet"])

    print(
        "Served percentage:",
        round(info["served_ratio"] * 100, 2)
    )

    print("Fleet:", info["fleet"])
    print("Frequencies:", info["frequencies"])

    print(
        "Total travel time:",
        info["travel_time"]["total"]
    )

    print(f"Best reward: {best['reward']:.10f}")

else:

    print("No feasible network found.")
    

print("Q-table size:", len(agent.q_table))
