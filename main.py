"""
Smart Grid Optimization - Mini Project
Author: Your Name
"""

import numpy as np
import matplotlib.pyplot as plt

# Sample load demand (kWh) for 24 hours
load_demand = np.array([30, 28, 25, 23, 22, 20, 25, 35, 50, 60, 65, 70,
                        75, 80, 85, 90, 95, 85, 70, 60, 55, 50, 40, 35])

# Renewable energy generation (kWh) – Solar + Wind
renewable = np.array([0, 0, 0, 0, 10, 20, 30, 40, 50, 60, 50, 40,
                      30, 20, 15, 10, 5, 0, 0, 0, 0, 0, 0, 0])

# Grid supply (before optimization)
grid_supply = load_demand

# Optimization: Use renewable first, then grid
optimized_grid = np.maximum(load_demand - renewable, 0)

# Cost assumption: Grid cost = 10 per kWh, Renewable = 0
initial_cost = np.sum(grid_supply * 10)
optimized_cost = np.sum(optimized_grid * 10)

# Print results
print("Initial Grid Cost:", initial_cost)
print("Optimized Grid Cost:", optimized_cost)
print("Savings Achieved:", initial_cost - optimized_cost)

# Plot results
plt.figure(figsize=(10,6))
plt.plot(load_demand, label="Load Demand", marker='o')
plt.plot(renewable, label="Renewable Generation", marker='o')
plt.plot(grid_supply, label="Grid Supply (Before Optimization)", linestyle="--")
plt.plot(optimized_grid, label="Grid Supply (After Optimization)", linestyle="--")
plt.xlabel("Hour of Day")
plt.ylabel("Energy (kWh)")
plt.title("Smart Grid Optimization - Load Balancing")
plt.legend()
plt.grid(True)
plt.show()
