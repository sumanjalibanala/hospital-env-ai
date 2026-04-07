def calculate_reward(patient, action):
    severity = patient["severity_score"]
    infection = patient["infection_risk"]

    reward = 0.0

    if action == "treat_now":
        if severity >= 7:
            reward = 1.0
        elif severity >= 5:
            reward = 0.5
        else:
            reward = 0.1

    elif action == "wait":
        if severity < 5:
            reward = 0.5
        else:
            reward = 0.1

    elif action == "send_home":
        if severity <= 4:
            reward = 1.0
        else:
            reward = 0.0

    elif action == "isolate_patient":
        if infection == "high":
            reward = 1.0
        elif infection == "medium":
            reward = 0.5
        else:
            reward = 0.1

    return reward