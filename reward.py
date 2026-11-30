
def calculate_reward(
    served_passengers,
    total_demand,
    total_travel_time,
    feasible=True
):

    # 1. Check feasibility

    if not feasible:
        return 0.0

    # 2. Prevent division by zero

    if total_demand <= 0:
        return 0.0

    if total_travel_time <= 0:
        return 0.0

    # 3. Calculate served demand ratio

    served_ratio = (
        served_passengers / total_demand
    )

    # 4. Calculate reward - Equation 16

    reward = (
        served_ratio / total_travel_time
    )

    return reward
