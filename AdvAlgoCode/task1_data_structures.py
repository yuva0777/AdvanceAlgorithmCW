import random
import time
import heapq
import matplotlib.pyplot as plt
import pandas as pd
from dataclasses import dataclass

@dataclass
class City:
    name: str
    latitude: float
    longitude: float
    population: int
    distance: float

def generate_city(index):
    return City(
        name=f"City_{index}",
        latitude=round(random.uniform(-90, 90), 4),
        longitude=round(random.uniform(-180, 180), 4),
        population=random.randint(1000, 1000000),
        distance=round(random.uniform(1, 500), 2)
    )

def generate_dataset(size):
    return [generate_city(i) for i in range(size)]

cities = generate_dataset(5)

for city in cities:
    print(city)


class BSTNode:
    def __init__(self, city):
        self.city = city
        self.left = None
        self.right = None

class BinarySearchTree:

    def __init__(self):
        self.root = None

    def insert(self, city):
        self.root = self._insert(self.root, city)

    def _insert(self, node, city):

        if node is None:
            return BSTNode(city)

        if city.name < node.city.name:
            node.left = self._insert(node.left, city)
        else:
            node.right = self._insert(node.right, city)

        return node
    


    #Search Function.///////
    def search(self, name):
        return self._search(self.root, name)

    def _search(self, node, name):

        if node is None:
            return None

        if node.city.name == name:
            return node.city

        if name < node.city.name:
            return self._search(node.left, name)

        return self._search(node.right, name)
    
    def inorder(self):
        self._inorder(self.root)

    def _inorder(self, node):

        if node:
            self._inorder(node.left)
            print(node.city)
            self._inorder(node.right)

# Create BST
bst = BinarySearchTree()

# Insert cities
cities = generate_dataset(10)

for city in cities:
    bst.insert(city)

print("Cities in BST (Inorder Traversal):")
bst.inorder()

print("\nSearching for City_5")

result = bst.search("City_5")

if result:
    print(result)
else:
    print("City not found")


class AVLNode:
    def __init__(self, city):
        self.city = city
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:

    def __init__(self):
        self.root = None

    def get_height(self, node):
        if node is None:
            return 0
        return node.height

    def get_balance(self, node):
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)
    
    def left_rotate(self, z):

        y = z.right
        T2 = y.left

        y.left = z
        z.right = T2

        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y
    
    def right_rotate(self, z):

        y = z.left
        T3 = y.right

        y.right = z
        z.left = T3

        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        return y
    
    def insert(self, city):
        self.root = self._insert(self.root, city)

    def _insert(self, node, city):

        if node is None:
            return AVLNode(city)

        if city.name < node.city.name:
            node.left = self._insert(node.left, city)
        else:
            node.right = self._insert(node.right, city)

        node.height = 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

        balance = self.get_balance(node)

        # Left Left
        if balance > 1 and city.name < node.left.city.name:
            return self.right_rotate(node)

        # Right Right
        if balance < -1 and city.name > node.right.city.name:
            return self.left_rotate(node)

        # Left Right
        if balance > 1 and city.name > node.left.city.name:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # Right Left
        if balance < -1 and city.name < node.right.city.name:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node
    
    def search(self, name):
        return self._search(self.root, name)

    def _search(self, node, name):

        if node is None:
            return None

        if node.city.name == name:
            return node.city

        if name < node.city.name:
            return self._search(node.left, name)

        return self._search(node.right, name)
    
    def inorder(self):
        self._inorder(self.root)

    def _inorder(self, node):

        if node:
            self._inorder(node.left)
            print(node.city)
            self._inorder(node.right)

 # Test AVL tree

print("\n===== AVL Tree =====")

avl = AVLTree()

cities = generate_dataset(10)

for city in cities:
    avl.insert(city)

print("\nCities in AVL Tree:")
avl.inorder()

print("\nSearching for City_5")

result = avl.search("City_5")

if result:
    print(result)
else:
    print("City not found")


#implementing the Min-Heap

class MinHeap:

    def __init__(self):
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left_child(self, i):
        return 2 * i + 1

    def right_child(self, i):
        return 2 * i + 2
    
    def insert(self, city):

        self.heap.append(city)

        current = len(self.heap) - 1

        while current > 0:

            parent = self.parent(current)

            if self.heap[parent].distance > self.heap[current].distance:

                self.heap[parent], self.heap[current] = \
                    self.heap[current], self.heap[parent]

                current = parent

            else:
                break

#Heapify

    def heapify(self, index):

        smallest = index

        left = self.left_child(index)
        right = self.right_child(index)

        if left < len(self.heap) and \
           self.heap[left].distance < self.heap[smallest].distance:

            smallest = left

        if right < len(self.heap) and \
           self.heap[right].distance < self.heap[smallest].distance:

            smallest = right

        if smallest != index:

            self.heap[index], self.heap[smallest] = \
                self.heap[smallest], self.heap[index]

            self.heapify(smallest)

    def extract_min(self):

        if len(self.heap) == 0:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]

        self.heap[0] = self.heap.pop()

        self.heapify(0)

        return root
    
    def display(self):

        for city in self.heap:
            print(city)

print("\n===== MIN HEAP =====")

heap = MinHeap()

cities = generate_dataset(10)

for city in cities:
    heap.insert(city)

print("\nCities stored in Heap:")
heap.display()

print("\nNearest City")

nearest = heap.extract_min()

print(nearest)



#Implementing Hash

class HashNode:
    def __init__(self, city):
        self.city = city
        self.next = None

class HashTable:

    def __init__(self, size=100):
        self.size = size
        self.table = [None] * size
    
    def hash_function(self, key):
        return sum(ord(char) for char in key) % self.size
    
    def insert(self, city):

        index = self.hash_function(city.name)

        new_node = HashNode(city)

        if self.table[index] is None:
            self.table[index] = new_node
            return

        current = self.table[index]

        while current.next:
            current = current.next

        current.next = new_node

    def search(self, name):

        index = self.hash_function(name)

        current = self.table[index]

        while current:

            if current.city.name == name:
                return current.city

            current = current.next

        return None

    def display(self):

        for i in range(self.size):

            current = self.table[i]

            if current:

                print(f"Bucket {i}")

                while current:
                    print("   ", current.city)
                    current = current.next
        
print("\n===== HASH TABLE =====")

hash_table = HashTable()

cities = generate_dataset(10)

for city in cities:
    hash_table.insert(city)

print("\nSearching for City_5")

result = hash_table.search("City_5")

if result:
    print(result)
else:
    print("City not found")


# Benchmark Function

def benchmark_structure(name, insert_function, dataset):

    start = time.perf_counter()

    for city in dataset:
        insert_function(city)

    end = time.perf_counter()

    execution_time = end - start

    print(f"{name}: {execution_time:.6f} seconds")

    return execution_time

sizes = [100, 1000, 10000]

bst_times = []

for size in sizes:

    dataset = generate_dataset(size)

    bst = BinarySearchTree()

    execution_time = benchmark_structure(
        f"BST ({size})",
        bst.insert,
        dataset
    )

    bst_times.append(execution_time)

avl_times = []

for size in sizes:

    dataset = generate_dataset(size)

    avl = AVLTree()

    execution_time = benchmark_structure(
        f"AVL ({size})",
        avl.insert,
        dataset
    )

    avl_times.append(execution_time)

heap_times = []

for size in sizes:

    dataset = generate_dataset(size)

    heap = MinHeap()

    execution_time = benchmark_structure(
        f"Min Heap ({size})",
        heap.insert,
        dataset
    )

    heap_times.append(execution_time)

hash_times = []

for size in sizes:

    dataset = generate_dataset(size)

    hash_table = HashTable()

    execution_time = benchmark_structure(
        f"Hash Table ({size})",
        hash_table.insert,
        dataset
    )

    hash_times.append(execution_time)

results = pd.DataFrame({
    "Nodes": sizes,
    "BST": bst_times,
    "AVL": avl_times,
    "Min Heap": heap_times,
    "Hash Table": hash_times
})

print(results)

plt.figure(figsize=(8,5))

plt.plot(sizes, bst_times, marker='o', label='BST')
plt.plot(sizes, avl_times, marker='o', label='AVL Tree')
plt.plot(sizes, heap_times, marker='o', label='Min Heap')
plt.plot(sizes, hash_times, marker='o', label='Hash Table')

plt.title("Execution Time Comparison of Data Structures")
plt.xlabel("Number of Nodes")
plt.ylabel("Execution Time (seconds)")
plt.xticks(sizes)
plt.grid(True)
plt.legend()

plt.show()