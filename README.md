# 🏥 Hospital ER Triage AI Environment

## 📌 Problem Statement
Managing patients in a hospital emergency room is complex. Doctors must prioritize patients based on severity, infection risk, and waiting time.

This project simulates a real-world hospital environment where an AI agent learns to make optimal treatment decisions.

---

## 🚀 Features

- Severity-based patient prioritization
- Infection risk handling (isolation decisions)
- Waiting time tracking
- Emergency patient arrivals
- Resource constraints (doctors, beds)
- Multi-step decision environment

---

## 🤖 AI Decision System

The agent can take actions:
- treat_now
- wait
- send_home
- isolate_patient

---

## 🎯 Tasks

- Easy → Few patients
- Medium → Includes infection + waiting
- Hard → Complex hospital scenario

---

## 📊 Reward System

- Score between 0.0 → 1.0
- Correct decisions → high reward
- Wrong decisions → low reward

---

## 📈 Evaluation

Example output:

Episode 1 Reward: 2.7  
Episode 2 Reward: 10.5  
Episode 3 Reward: 9.6  

Average Score: 6.9+

---

## ⚙️ Run Instructions

```bash
python test_env.py
python -m agent.baseline
python evaluate.py