# test_env.py
from env.environment import HospitalEnv
import random

# Create environment
env = HospitalEnv(difficulty="medium", num_doctors=3, max_beds=5)

# Reset environment to start
state = env.reset()
print("Initial state:")
print(state)

# Simulate 5 time steps
for t in range(5):
    actions = []
    # Randomly choose action for each waiting patient
    for patient in state["waiting_patients"]:
        actions.append(random.choice(["treat_now","wait","send_home","isolate_patient"]))

    new_state, reward, done = env.step(actions)
    print(f"\n--- Time step {t+1} ---")
    print("Actions taken:", actions)
    print("Reward received:", reward)
    print("New state:", new_state)