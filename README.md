The Smart Budget Conflict Resolver System is a decision-support application that resolves conflicts when multiple departments request limited budget resources.
Instead of manual or biased decision-making, the system uses a transparent, rule-based algorithm to allocate funds fairly based on multiple factors like impact, urgency, and user-defined importance.
Problem Statement

In organizations (startups, clubs, teams), departments often compete for limited budgets.
This leads to:

Conflicts and disagreements
Lack of transparency in decisions
Perceived unfairness

This project solves the problem by introducing a structured, fair, and explainable allocation system.
Key Features
⚖️ Conflict Detection
Automatically detects when total requested budget exceeds available funds.
📊 Weighted Decision System
Allocates budget using:
ROI (impact)
Urgency
Preference weight (importance given by user)
🔄 Fair Allocation Algorithm
Uses an iterative proportional allocation (water-filling) approach
Ensures no department is over-allocated beyond its request
📈 Visualization Dashboard
Built with Streamlit
Includes:
Budget comparison charts (Requested vs Allocated)
Satisfaction scores
Score distribution (pie chart)
Fairness trend graph
😊 Satisfaction Metrics
Calculates individual satisfaction:
Satisfaction = (Allocated / Requested) × 100
⚖️ Fairness Score
Based on variance of satisfaction across departments
Ensures balanced outcomes
🔍 Transparent Decision Explanation
Clearly shows:
Scores
Allocation
Satisfaction for each department
🧠 System Workflow
User Input → Conflict Detection → Scoring → Allocation → Metrics → Visualization
⚙️ Tech Stack
Python
Streamlit (UI Dashboard)
Pandas (Data Processing)
Matplotlib (Graphs & Visualization)
