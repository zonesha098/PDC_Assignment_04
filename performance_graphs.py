
import matplotlib.pyplot as plt

# Benchmark results
workers = [1, 2, 4, 8]
speedup = [0.5182, 0.7533, 0.6445, 0.8246]
efficiency = [51.82, 37.67, 16.11, 10.31]

# Graph 1: Speedup
plt.figure(figsize=(8, 5))
plt.plot(workers, speedup, marker='o')
plt.title("Speedup vs Number of Workers")
plt.xlabel("Number of Workers")
plt.ylabel("Speedup")
plt.xticks(workers)
plt.grid(True)
plt.savefig("speedup_graph.png", dpi=300, bbox_inches="tight")
plt.show()

# Graph 2: Efficiency
plt.figure(figsize=(8, 5))
plt.plot(workers, efficiency, marker='o')
plt.title("Efficiency vs Number of Workers")
plt.xlabel("Number of Workers")
plt.ylabel("Efficiency (%)")
plt.xticks(workers)
plt.grid(True)
plt.savefig("efficiency_graph.png", dpi=300, bbox_inches="tight")
plt.show()

print("Both performance graphs created successfully!")
