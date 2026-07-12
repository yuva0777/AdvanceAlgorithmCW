import random
import time
import matplotlib.pyplot as plt
import pandas as pd

graph = {
    0: [1, 2],
    1: [0, 2, 3],
    2: [0, 1, 4],
    3: [1, 4],
    4: [2, 3]
}

def greedy_coloring(graph):

    color = {}

    for vertex in graph:

        used = set()

        for neighbour in graph[vertex]:

            if neighbour in color:
                used.add(color[neighbour])

        c = 0

        while c in used:
            c += 1

        color[vertex] = c

    return color


print("===== GREEDY GRAPH COLOURING =====")

start = time.perf_counter()

greedy_solution = greedy_coloring(graph)

greedy_time = time.perf_counter() - start

print("Colour Assignment:")

for vertex, colour in greedy_solution.items():
    print(f"Vertex {vertex}: Colour {colour}")

print(f"\nExecution Time: {greedy_time:.8f} seconds")


#local Searching 
def local_search(graph, colors):

    improved = colors.copy()

    vertices = list(graph.keys())

    for vertex in vertices:

        current_color = improved[vertex]

        for new_color in range(current_color):

            valid = True

            for neighbour in graph[vertex]:

                if improved[neighbour] == new_color:
                    valid = False
                    break

            if valid:
                improved[vertex] = new_color
                break

    return improved

print("\n===== LOCAL SEARCH =====")

start = time.perf_counter()

local_solution = local_search(graph, greedy_solution)

local_time = time.perf_counter() - start

print("Colour Assignment:")

for vertex, colour in local_solution.items():
    print(f"Vertex {vertex}: Colour {colour}")

print(f"\nExecution Time: {local_time:.8f} seconds")

# Comparing 
results = pd.DataFrame({

    "Heuristic": [
        "Greedy",
        "Local Search"
    ],

    "Execution Time (seconds)": [
        greedy_time,
        local_time
    ],

    "Colours Used": [
        len(set(greedy_solution.values())),
        len(set(local_solution.values()))
    ]

})

print("\n===== HEURISTIC COMPARISON =====")
print(results)

plt.figure(figsize=(6,4))

plt.bar(
    results["Heuristic"],
    results["Execution Time (seconds)"]
)

plt.title("Heuristic Runtime Comparison")
plt.xlabel("Heuristic")
plt.ylabel("Execution Time (seconds)")

plt.grid(axis="y")

plt.show()