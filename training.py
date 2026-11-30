
def run_episode(env, agent, verbose=False):

    # 1. Start a new episode

    state = env.reset()
    done = False

    step_count = 0

    # 2. Run until episode finishes

    while not done:

        actions = env.get_available_actions()

        if not actions:
            raise RuntimeError("No available actions.")

        # 3. Agent selects an action

        action = agent.select_action(
            state,
            actions
        )

        # 4. Environment executes the action

        state, reward, done, info = env.step(
            action
        )

        step_count += 1

        # 5. Display step information

        if verbose:

            print("Step:", step_count)
            print("Action:", action)
            print("State:", state)
            print(f"Reward: {reward:.10f}")
            print("Served:", info["served"])
            print("Fleet:", info["fleet"])
            print("Done:", done)
            print("------------------------")

    # 6. Return final network performance

    return {
        "state": state,
        "reward": reward,
        "steps": step_count,
        "info": info
    }
