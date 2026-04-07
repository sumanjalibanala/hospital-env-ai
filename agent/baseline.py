from env.environment import HospitalEnv


# 🔹 Single decision function (used in evaluation)
def get_action(patient):
    if patient["severity_score"] >= 8:
        return "treat_now"
    elif patient["waiting_time"] > 2:
        return "treat_now"
    elif patient["infection_risk"] == "high":
        return "isolate_patient"
    elif patient["severity_score"] <= 4:
        return "send_home"
    else:
        return "wait"


class BaselineAgent:
    def __init__(self):
        pass

    def decide_actions(self, state):
        actions = []
        for patient in state["waiting_patients"]:
            actions.append(get_action(patient))
        return actions


# 🔹 Run agent manually
if __name__ == "__main__":
    env = HospitalEnv(difficulty="medium", num_doctors=3, max_beds=5)
    agent = BaselineAgent()
    
    state = env.reset()
    print("Initial State:", state)

    for t in range(5):
        actions = agent.decide_actions(state)
        state, reward, done = env.step(actions)

        print(f"\n--- Time Step {t+1} ---")
        print("Actions:", actions)
        print("Reward:", reward)
        print("New State:", state)