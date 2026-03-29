# Delivery Optimization System

## Objective
To optimize delivery allocation among three delivery agents based on priority and distance while balancing workload.

## Dataset
Input dataset contains:
Location ID
Distance from warehouse

Priority is derived from distance:
High → distance < 10
Medium → distance 10–25
Low → distance > 25

## Methodology
Step 1: Read CSV file  
Step 2: Data preprocessing  
Step 3: Priority assignment  
Step 4: Sorting deliveries  
Step 5: Greedy load balancing algorithm  
Step 6: Output generation  

## Algorithm Used
Greedy Load Balancing Algorithm
Each delivery is assigned to the agent with minimum current total distance.

## Results
Agent1 Total Distance: 1253354.5  
Agent2 Total Distance: 1253154.8  
Agent3 Total Distance: 1253251.6  

Distance difference: 199.7

This shows balanced workload distribution.

## Tools Used
Python
Pandas
VS Code

## Files Included
delivery_optimizer.py → Source code  
Delivery_Logistics.csv → Input dataset  
output.csv → Generated output  
README.md → Documentation

## Author
NIVETHITHA.P