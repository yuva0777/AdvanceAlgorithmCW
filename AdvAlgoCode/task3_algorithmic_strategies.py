import time
import random
import bisect
import matplotlib.pyplot as plt
import pandas as pd

from dataclasses import dataclass

@dataclass
class Job:
    start: int
    end: int
    profit: int


jobs = [
    Job(1, 3, 50),
    Job(2, 5, 20),
    Job(4, 6, 70),
    Job(6, 7, 60),
    Job(5, 8, 30),
    Job(7, 9, 40)
]

jobs.sort(key=lambda job: job.end)
print("Jobs Sorted by End Time:\n")

for job in jobs:
    print(job)

def latest_non_conflict(jobs, index):

    for i in range(index - 1, -1, -1):

        if jobs[i].end <= jobs[index].start:
            return i

    return -1

def weighted_job_scheduling(jobs):

    n = len(jobs)

    dp = [0] * n

    dp[0] = jobs[0].profit

    for i in range(1, n):

        include_profit = jobs[i].profit

        previous = latest_non_conflict(jobs, i)

        if previous != -1:
            include_profit += dp[previous]

        dp[i] = max(include_profit, dp[i - 1])

    return dp[-1]

print("\n===== WEIGHTED JOB SCHEDULING =====")

start = time.perf_counter()

maximum_profit = weighted_job_scheduling(jobs)

end = time.perf_counter()

print(f"Maximum Profit = {maximum_profit}")

print(f"Execution Time = {end - start:.8f} seconds")

#Sample data

arrival = [900, 940, 950, 1100, 1500, 1800]

departure = [910, 1200, 1120, 1130, 1900, 2000]

#Greedy Algorithm

def minimum_platforms(arrival, departure):

    arrival.sort()
    departure.sort()

    platform_needed = 1
    max_platforms = 1

    i = 1
    j = 0

    while i < len(arrival) and j < len(departure):

        if arrival[i] <= departure[j]:

            platform_needed += 1
            i += 1

        else:

            platform_needed -= 1
            j += 1

        max_platforms = max(max_platforms, platform_needed)

    return max_platforms

print("\n===== MINIMUM NUMBER OF PLATFORMS =====")

start = time.perf_counter()

platforms = minimum_platforms(arrival, departure)

end = time.perf_counter()

print(f"Minimum Platforms Required = {platforms}")

print(f"Execution Time = {end - start:.8f} seconds")


#Backtracking


graph = [
    [0, 1, 1, 0, 1],
    [1, 0, 1, 1, 0],
    [1, 1, 0, 1, 1],
    [0, 1, 1, 0, 1],
    [1, 0, 1, 1, 0]
]

def is_safe(v, graph, path, position):

    # Must be adjacent to previous vertex
    if graph[path[position - 1]][v] == 0:
        return False

    # Vertex already included
    if v in path:
        return False

    return True

def hamiltonian_util(graph, path, position):

    if position == len(graph):

        if graph[path[position - 1]][path[0]] == 1:
            return True

        return False

    for vertex in range(1, len(graph)):

        if is_safe(vertex, graph, path, position):

            path[position] = vertex

            if hamiltonian_util(graph, path, position + 1):
                return True

            path[position] = -1

    return False

#main func
def hamiltonian_cycle(graph):

    path = [-1] * len(graph)

    path[0] = 0

    if not hamiltonian_util(graph, path, 1):

        print("No Hamiltonian Cycle Found")

        return False

    print("Hamiltonian Cycle:")

    print(path + [path[0]])

    return True

print("\n===== HAMILTONIAN CYCLE =====")

start = time.perf_counter()

hamiltonian_cycle(graph)

end = time.perf_counter()

print(f"\nExecution Time = {end - start:.8f} seconds")


#Benchmark algo
print("\n===== PERFORMANCE COMPARISON =====")

# Dynamic Programming
start = time.perf_counter()
weighted_job_scheduling(jobs)
dp_time = time.perf_counter() - start

# Greedy
start = time.perf_counter()
minimum_platforms(arrival, departure)
greedy_time = time.perf_counter() - start

# Backtracking
start = time.perf_counter()
hamiltonian_cycle(graph)
backtracking_time = time.perf_counter() - start

results = pd.DataFrame({
    "Algorithm": [
        "Dynamic Programming",
        "Greedy",
        "Backtracking"
    ],
    "Execution Time (seconds)": [
        dp_time,
        greedy_time,
        backtracking_time
    ]
})

print("\nPerformance Results")
print(results)

plt.figure(figsize=(7,5))

plt.bar(
    results["Algorithm"],
    results["Execution Time (seconds)"]
)

plt.title("Execution Time Comparison")
plt.xlabel("Algorithm")
plt.ylabel("Execution Time (seconds)")

plt.grid(axis="y")

plt.show()


