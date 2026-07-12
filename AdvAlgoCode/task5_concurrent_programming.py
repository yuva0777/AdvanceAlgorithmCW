import threading
import random
import time
import pandas as pd
import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor

lock = threading.Lock()

completed_tasks = 0
data = random.sample(range(1, 100000), 10000)

def merge(left, right):

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    middle = len(arr) // 2

    left = merge_sort(arr[:middle])

    right = merge_sort(arr[middle:])

    return merge(left, right)

print("===== SEQUENTIAL MERGE SORT =====")

copy_data = data.copy()

start = time.perf_counter()

merge_sort(copy_data)

sequential_time = time.perf_counter() - start

print(f"Execution Time: {sequential_time:.6f} seconds")

#parallel merge sort

def parallel_merge_sort(arr, max_depth, depth=0):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = arr[:mid]
    right = arr[mid:]

    if depth < max_depth:

        with ThreadPoolExecutor(max_workers=2) as executor:

            left_future = executor.submit(
                parallel_merge_sort,
                left,
                max_depth,
                depth + 1
            )

            right_future = executor.submit(
                parallel_merge_sort,
                right,
                max_depth,
                depth + 1
            )

            left = left_future.result()
            right = right_future.result()

    else:

        left = merge_sort(left)
        right = merge_sort(right)

    global completed_tasks

    with lock:
         completed_tasks += 1
    
    return merge(left, right)

thread_counts = [1, 2, 4, 8]

execution_times = []

for threads in thread_counts:

    print(f"\nRunning with {threads} thread(s)...")

    data_copy = data.copy()

    depth = {
        1: 0,
        2: 1,
        4: 2,
        8: 3
    }[threads]

    start = time.perf_counter()

    if threads == 1:
        merge_sort(data_copy)
    else:
        parallel_merge_sort(data_copy, depth)

    end = time.perf_counter()

    execution_time = end - start

    execution_times.append(execution_time)

    print(f"Execution Time: {execution_time:.6f} seconds")

speedups = []

baseline = execution_times[0]

for t in execution_times:
    speedups.append(baseline / t)


results = pd.DataFrame({

    "Threads": thread_counts,

    "Execution Time": execution_times,

    "Speedup": speedups

})
print("\nCompleted Parallel Tasks:", completed_tasks)
print(results)

plt.figure(figsize=(7,5))

plt.plot(
    thread_counts,
    speedups,
    marker="o"
)

plt.title("Speedup vs Thread Count")

plt.xlabel("Number of Threads")

plt.ylabel("Speedup")

plt.xticks(thread_counts)

plt.grid(True)

plt.show()