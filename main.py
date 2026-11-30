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

env = TransitEnvironment(
    graph,
    demand,
    max_stops=8,
    max_routes=15
)

agent = RandomAgent(seed=42)




def run_episodes(env, agent, num_episodes=20):

    history = []

    best_result = None

    for episode in range(1, num_episodes + 1):

        # Run one complete episode

        result = run_episode(
            env,
            agent,
            verbose=False
        )

        info = result["info"]

        history.append(result)

        # Check whether this is the best
        # feasible final network so far

        if info["feasible"] and info["served"] > 0:

            if (
                best_result is None
                or result["reward"] > best_result["reward"]
            ):

                best_result = result

        # Display episode performance

        print(
            f"Episode: {episode:3d} | "
            f"Steps: {result['steps']:3d} | "
            f"Served: {info['served_ratio'] * 100:6.2f}% | "
            f"Fleet: {info['fleet']:3d} | "
            f"Reward: {result['reward']:.10f} | "
            f"Feasible: {info['feasible']}"
        )

    return history, best_result

history, best_result = run_episodes(
    env,
    agent,
    num_episodes=20,
)

import matplotlib.pyplot as plt


episode_numbers = list(
    range(1, len(history) + 1)
)

rewards = [
    result["reward"]
    for result in history
]

plt.plot(
    episode_numbers,
    rewards,
    label="Episode reward"
)

plt.xlabel("Episode")
plt.ylabel("Reward")
plt.title("Random Agent Performance")
plt.legend()
plt.grid(True)
plt.show()