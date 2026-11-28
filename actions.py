from route_state import start_route, add_stop

def get_available_actions(
    graph,
    state,
    max_stops=8,
    max_routes=15
):

    actions = []

    # 1. Start the first route
    if not state:

        for stop in sorted(graph.nodes()):
            actions.append(("NEW_ROUTE", stop))

        return actions

    current_route = state[-1]
    current_stop = current_route[-1]

    # 2. Extend the current route
    if len(current_route) < max_stops:

        for stop in sorted(graph.neighbors(current_stop)):

            if stop not in current_route:

                actions.append(("ADD", stop))

    # 3. Start another route
    if len(current_route) >= 2:

        if len(state) < max_routes:

            for stop in sorted(graph.nodes()):

                actions.append(("NEW_ROUTE", stop))

    # 4. End network construction
    if len(current_route) >= 2:

        actions.append(("END", None))

    return actions



def apply_action(
    graph,
    state,
    action,
    max_stops=8,
    max_routes=15
):

    available_actions = get_available_actions(
        graph,
        state,
        max_stops,
        max_routes
    )

    if action not in available_actions:

        raise ValueError(
            f"Invalid action: {action}"
        )

    action_type, stop = action

    if action_type == "ADD":

        new_state = add_stop(state, stop)

        return new_state, False

    elif action_type == "NEW_ROUTE":

        new_state = start_route(state, stop)

        return new_state, False

    elif action_type == "END":

        return state, True
