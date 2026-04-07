from env.environment import HospitalEnv

def run_demo():
    env = HospitalEnv(difficulty="medium")
    state = env.reset()

    print("Initial State:")
    print(state)

    for step in range(5):
        actions = []
        for patient in state["waiting_patients"]:
            if patient["severity_score"] >= 7:
                actions.append("treat_now")
            elif patient["infection_risk"] == "high":
                actions.append("isolate_patient")
            else:
                actions.append("wait")

        state, reward, done = env.step(actions)

        print(f"\nStep {step+1}")
        print("Actions:", actions)
        print("Reward:", reward)

if __name__ == "__main__":
    run_demo()