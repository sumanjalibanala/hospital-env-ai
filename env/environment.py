# env/environment.py
from env.reward import calculate_reward
import random

class HospitalEnv:
    def __init__(self, difficulty="easy", num_doctors=3, max_beds=5):
        self.difficulty = difficulty
        self.num_doctors = num_doctors
        self.max_beds = max_beds
        self.reset()

    def reset(self):
        """Reset environment to a new scenario"""
        self.waiting_patients = self._generate_patients()
        self.active_patients = []
        self.treated_patients = []
        self.time_step = 0
        return self._get_state()

    def _generate_patients(self):
        """Generate patients based on difficulty level"""
        num_patients = {"easy":3, "medium":5, "hard":10}[self.difficulty]
        patients = []
        for _ in range(num_patients):
            patient = {
                "severity_score": random.randint(1,10),
                "age": random.randint(1,90),
                "heart_rate": random.randint(50,180),
                "blood_pressure": (random.randint(90,160), random.randint(60,100)),
                "waiting_time": 0,
                "infection_risk": random.choice(["low","medium","high"])
            }
            patients.append(patient)
        return patients

    def _get_state(self):
        """Return environment state"""
        return {
            "waiting_patients": self.waiting_patients,
            "active_patients": self.active_patients,
            "treated_patients": self.treated_patients,
            "time_step": self.time_step
        }

    def step(self, actions):
        """
        actions: list of actions per patient
        Possible actions: "treat_now", "wait", "send_home", "isolate_patient"
        """
        rewards = []
        new_active = []
        new_waiting = []
        max_doctors = self.num_doctors

        for i, patient in enumerate(self.waiting_patients):
            action = actions[i]
            reward = 0

            if action == "treat_now":
                if max_doctors > 0:
                    new_active.append(patient)
                    max_doctors -= 1
                    reward = calculate_reward(patient, action)  # higher severity → higher reward
                else:
                    reward -= 0.5  # no doctors available

            elif action == "wait":
                patient["waiting_time"] += 1
                new_waiting.append(patient)
                reward += 0.1 if patient["severity_score"] < 5 else -0.2

            elif action == "send_home":
                if patient["severity_score"] <= 4:
                    reward += 0.5
                else:
                    reward -= 1

            elif action == "isolate_patient":
                if patient["infection_risk"]=="high":
                    reward += 0.5
                else:
                    reward -= 0.2
                new_waiting.append(patient)

            else:
                reward -= 0.5  # invalid action

            rewards.append(reward)

        # Update environment
        self.waiting_patients = new_waiting
        self.active_patients.extend(new_active)
        self.treated_patients.extend(self.active_patients)
        self.active_patients = []

        # Random emergency
        if random.random() < 0.2:
            self.waiting_patients.append({
                "severity_score": random.randint(5,10),
                "age": random.randint(1,90),
                "heart_rate": random.randint(60,180),
                "blood_pressure": (random.randint(90,160), random.randint(60,100)),
                "waiting_time": 0,
                "infection_risk": random.choice(["low","medium","high"])
            })

        self.time_step += 1
        return self._get_state(), sum(rewards), False  # episode not done