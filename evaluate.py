from env.environment import HospitalEnv
from agent.baseline import get_action


def run_evaluation(episodes=5, difficulty="medium"):
    total_score = 0

    for ep in range(episodes):
        env = HospitalEnv(difficulty=difficulty, num_doctors=3, max_beds=5)
        state = env.reset()

        episode_reward = 0

        for step in range(10):
            actions = []

            for patient in state["waiting_patients"]:
                action = get_action(patient)
                actions.append(action)

            state, reward, done = env.step(actions)
            episode_reward += reward

        print(f"Episode {ep+1} Reward: {episode_reward}")
        total_score += episode_reward

    avg_score = total_score / episodes
    print("\nAverage Score:", avg_score)


if __name__ == "__main__":
    run_evaluation()