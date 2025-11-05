# -*- coding: utf-8 -*-
# Smart Home Energy Advisor Expert System
# By: 72-Darshana Gourihar Jamage

import json
import time

print("=== Welcome to the Smart Home Energy Advisor Expert System ===\n")

# Step 1: Collect user inputs
weather = input("What’s the weather like? (hot/cold/mild): ").lower()
time_of_day = input("What time of day is it? (morning/afternoon/night): ").lower()
devices = input("Are many electrical devices running? (yes/no): ").lower()

# Step 2: Load knowledge base from JSON file
try:
    with open("knowledge_base.json", "r", encoding="utf-8") as file:
        knowledge = json.load(file)
except FileNotFoundError:
    print("\nError: knowledge_base.json file not found!")
    exit()

rules = knowledge["rules"]
recommendations = []

# Step 3: Apply rules (simple forward chaining)
for rule in rules:
    conditions = rule["conditions"]
    match = True
    for key, value in conditions.items():
        if key == "weather" and weather != value:
            match = False
        elif key == "time_of_day" and time_of_day != value:
            match = False
        elif key == "devices" and devices != value:
            match = False
    if match:
        recommendations.append(rule["advice"])

# Step 4: Simulate reasoning process
print("\nAnalyzing your inputs", end="")
for _ in range(3):
    print(".", end="", flush=True)
    time.sleep(0.7)

# Step 5: Display results
print("\n\n=== SMART HOME ENERGY RECOMMENDATIONS ===")
if recommendations:
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec}")
else:
    print("No specific recommendations found. You’re doing great already!")

# Step 6: Additional insight
if len(recommendations) > 3:
    print("\nTip: You could benefit from a smart energy monitoring system.")
else:
    print("\nYour energy setup looks efficient.")

print("\nThank you for using the Smart Home Energy Advisor!")
