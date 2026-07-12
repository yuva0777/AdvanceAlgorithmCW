import heapq
import time
import random
import matplotlib.pyplot as plt

graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('C', 5), ('D', 10)],
    'C': [('D', 3), ('E', 7)],
    'D': [('E', 1)],
    'E': []
}
print("Transportation Network\n")

for city in graph:
    print(f"{city} -> {graph[city]}")


#Implement Dijkstra's Algorithm

def dijkstra(graph, start):

    # Initialize distances
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    # Priority queue
    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        # Skip outdated entries
        if current_distance > distances[current_node]:
            continue

        # Visit neighbours
        for neighbour, weight in graph[current_node]:

            distance = current_distance + weight

            if distance < distances[neighbour]:
                distances[neighbour] = distance
                heapq.heappush(priority_queue, (distance, neighbour))

    return distances

print("===== DIJKSTRA'S ALGORITHM =====")

start_time = time.perf_counter()

distances = dijkstra(graph, 'A')

end_time = time.perf_counter()

print("\nShortest distances from City A:\n")

for city, distance in distances.items():
    print(f"A -> {city} = {distance}")

print(f"\nExecution Time: {end_time - start_time:.8f} seconds")

#Creating an Undirected Graph
undirected_graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 5), ('D', 10)],
    'C': [('A', 2), ('B', 5), ('D', 3), ('E', 7)],
    'D': [('B', 10), ('C', 3), ('E', 1)],
    'E': [('C', 7), ('D', 1)]
}

#implementing prism algo
def prim(graph, start):

    visited = set()

    minimum_spanning_tree = []

    priority_queue = [(0, start, None)]

    total_cost = 0

    while priority_queue:

        weight, current, parent = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)

        if parent is not None:
            minimum_spanning_tree.append((parent, current, weight))
            total_cost += weight

        for neighbour, edge_weight in graph[current]:
            if neighbour not in visited:
                heapq.heappush(priority_queue, (edge_weight, neighbour, current))

    return minimum_spanning_tree, total_cost

#Test
print("\n===== PRIM'S ALGORITHM =====")

start_time = time.perf_counter()

mst, total_cost = prim(undirected_graph, 'A')

end_time = time.perf_counter()

print("\nMinimum Spanning Tree:\n")

for edge in mst:
    print(f"{edge[0]} -> {edge[1]} (Weight = {edge[2]})")

print(f"\nTotal Cost = {total_cost}")

print(f"Execution Time: {end_time - start_time:.8f} seconds")

# bellman ford algorithm
def bellman_ford(graph, start):

    # Initialize distances
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    vertices = list(graph.keys())

    # Relax all edges |V|-1 times
    for _ in range(len(vertices) - 1):

        for node in graph:

            for neighbour, weight in graph[node]:

                if distances[node] != float('inf') and \
                   distances[node] + weight < distances[neighbour]:

                    distances[neighbour] = distances[node] + weight

    # Check for negative cycles
    for node in graph:

        for neighbour, weight in graph[node]:

            if distances[node] != float('inf') and \
               distances[node] + weight < distances[neighbour]:

                print("Negative weight cycle detected!")
                return None

    return distances

print("\n===== BELLMAN-FORD ALGORITHM =====")

start_time = time.perf_counter()

distances = bellman_ford(graph, 'A')

end_time = time.perf_counter()

if distances:

    print("\nShortest distances from City A:\n")

    for city, distance in distances.items():
        print(f"A -> {city} = {distance}")

print(f"\nExecution Time: {end_time - start_time:.8f} seconds")

#Benchmarking the Algorithms

print("\n===== PERFORMANCE COMPARISON =====")

# Dijkstra
start = time.perf_counter()
dijkstra(graph, 'A')
dijkstra_time = time.perf_counter() - start

# Prim
start = time.perf_counter()
prim(undirected_graph, 'A')
prim_time = time.perf_counter() - start

# Bellman-Ford
start = time.perf_counter()
bellman_ford(graph, 'A')
bellman_time = time.perf_counter() - start

print(f"Dijkstra      : {dijkstra_time:.8f} seconds")
print(f"Prim          : {prim_time:.8f} seconds")
print(f"Bellman-Ford  : {bellman_time:.8f} seconds")

import pandas as pd

results = pd.DataFrame({
    "Algorithm": ["Dijkstra", "Prim", "Bellman-Ford"],
    "Execution Time (seconds)": [
        dijkstra_time,
        prim_time,
        bellman_time
    ]
})

print("\nPerformance Results")
print(results)

plt.figure(figsize=(7,5))

plt.bar(
    results["Algorithm"],
    results["Execution Time (seconds)"]
)

plt.title("Execution Time of Graph Algorithms")
plt.xlabel("Algorithm")
plt.ylabel("Time (seconds)")

plt.grid(axis="y")

plt.show()