import json
import os
import subprocess
import sys
import tempfile

CODES = {
    "1": (
        "Library Management",
        '''from collections import defaultdict, Counter

class Library:
    def __init__(self):
        self.member_record = {}
        self.book_record = {}

    def add_member(self, member_id, borrowed_count):
        self.member_record[member_id] = borrowed_count

    def add_book(self, book_title, borrow_count):
        self.book_record[book_title] = borrow_count

    def compute_average_books_borrowed(self):
        total = sum(self.member_record.values())
        count = len(self.member_record)
        return total / count if count > 0 else 0

    def book_with_highest_and_lowest_borrowing(self):
        if not self.book_record:
            return None, None
        highest = max(self.book_record.items(), key=lambda x: x[1])
        lowest = min(self.book_record.items(), key=lambda x: x[1])
        return highest, lowest

    def count_members_with_zero_borrowings(self):
        return sum(1 for count in self.member_record.values() if count == 0)

    def most_frequently_borrowed_book(self):
        if not self.book_record:
            return None
        count_freq = Counter(self.book_record.values())
        mode_count = count_freq.most_common(1)[0][0]
        return [book for book, count in self.book_record.items() if count == mode_count]


lib = Library()

lib.add_member("M001", 3)
lib.add_member("M002", 0)
lib.add_member("M003", 5)
lib.add_member("M004", 0)

lib.add_book("Python Basics", 10)
lib.add_book("C++ Guide", 5)
lib.add_book("Java Handbook", 10)
lib.add_book("Data Science", 2)

print("Average books borrowed:", lib.compute_average_books_borrowed())

highest, lowest = lib.book_with_highest_and_lowest_borrowing()
print("Book with highest borrowing:", highest)
print("Book with lowest borrowing:", lowest)

print("Number of members who borrowed 0 books:", lib.count_members_with_zero_borrowings())
print("Most frequently borrowed book(s):", lib.most_frequently_borrowed_book())
'''
    ),
    "2": (
        "Linear & Binary Search",
        '''customer_ids = [105, 203, 307, 412, 518, 625, 734]

def linear_search(ids, target):
    for i in range(len(ids)):
        if ids[i] == target:
            return i
    return -1

def binary_search(ids, target):
    left = 0
    right = len(ids) - 1

    while left <= right:
        mid = (left + right) // 2

        if ids[mid] == target:
            return mid
        elif ids[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

target = int(input("Enter customer account ID to search: "))

result = linear_search(customer_ids, target)

if result != -1:
    print("Linear Search: Customer ID found at position", result)
else:
    print("Linear Search: Customer ID not found")

result = binary_search(customer_ids, target)

if result != -1:
    print("Binary Search: Customer ID found at position", result)
else:
    print("Binary Search: Customer ID not found")
'''
    ),
    "3": (
        "Selection & Bubble Sort",
        '''def selection_sort(salaries):
    arr = salaries.copy()
    n = len(arr)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


def bubble_sort(salaries):
    arr = salaries.copy()
    n = len(arr)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


n = int(input("Enter the number of employees: "))

salaries = []
for i in range(n):
    salary = float(input(f"Enter salary of employee {i + 1}: "))
    salaries.append(salary)

selection_sorted = selection_sort(salaries)
print("\\nSalaries after Selection Sort:")
print(selection_sorted)

bubble_sorted = bubble_sort(salaries)
print("\\nSalaries after Bubble Sort:")
print(bubble_sorted)

top_five = bubble_sorted[-5:][::-1]

print("\\nTop Five Highest Salaries:")
for salary in top_five:
    print(f"{salary:.2f}")
'''
    ),
    "4": (
        "Text Editor Undo/Redo",
        '''class TextEditor:
    def __init__(self):
        self.document = ""
        self.undo_stack = []
        self.redo_stack = []

    def make_change(self, new_text):
        self.undo_stack.append(self.document)
        self.document = new_text
        self.redo_stack.clear()
        print("Change made.")

    def undo(self):
        if not self.undo_stack:
            print("Nothing to undo.")
            return
        self.redo_stack.append(self.document)
        self.document = self.undo_stack.pop()
        print("Undo successful.")

    def redo(self):
        if not self.redo_stack:
            print("Nothing to redo.")
            return
        self.undo_stack.append(self.document)
        self.document = self.redo_stack.pop()
        print("Redo successful.")

    def display(self):
        print("\\nCurrent Document:")
        print(self.document)


editor = TextEditor()

while True:
    print("\\n--- Text Editor ---")
    print("1. Make a Change")
    print("2. Undo")
    print("3. Redo")
    print("4. Display Document")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        new_text = input("Enter new document text: ")
        editor.make_change(new_text)
    elif choice == "2":
        editor.undo()
    elif choice == "3":
        editor.redo()
    elif choice == "4":
        editor.display()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
'''
    ),
    "5": (
        "Event Processing Queue",
        '''from collections import deque

class EventQueue:
    def __init__(self):
        self.queue = deque()

    def add_event(self, event):
        self.queue.append(event)
        print(f"Event '{event}' added to the queue.")

    def process_next_event(self):
        if not self.queue:
            print("No events to process.")
            return
        event = self.queue.popleft()
        print(f"Processing event: {event}")

    def display_pending_events(self):
        if not self.queue:
            print("No pending events.")
            return
        print("\\nPending Events:")
        for event in self.queue:
            print("-", event)

    def cancel_event(self, event):
        if event in self.queue:
            self.queue.remove(event)
            print(f"Event '{event}' cancelled.")
        else:
            print(f"Event '{event}' not found or already processed.")


event_system = EventQueue()

while True:
    print("\\n--- Event Processing System ---")
    print("1. Add Event")
    print("2. Process Next Event")
    print("3. Display Pending Events")
    print("4. Cancel Event")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        event = input("Enter event name: ")
        event_system.add_event(event)
    elif choice == "2":
        event_system.process_next_event()
    elif choice == "3":
        event_system.display_pending_events()
    elif choice == "4":
        event = input("Enter event to cancel: ")
        event_system.cancel_event(event)
    elif choice == "5":
        print("Exiting Event Processing System...")
        break
    else:
        print("Invalid choice! Please try again.")
'''
    ),
    "6": (
        "Hash Table Chaining",
        '''class HashTable:
    def __init__(self):
        self.size = 10
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self.hash_function(key)

        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                print("Key updated successfully.")
                return

        self.table[index].append((key, value))
        print("Key inserted successfully.")

    def search(self, key):
        index = self.hash_function(key)

        for k, v in self.table[index]:
            if k == key:
                print("Value found:", v)
                return v

        print("Key not found.")
        return None

    def delete(self, key):
        index = self.hash_function(key)

        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                print("Key deleted successfully.")
                return

        print("Key not found.")

    def display(self):
        print("\\nHash Table:")
        for i in range(self.size):
            print(i, ":", self.table[i])


ht = HashTable()

while True:
    print("\\n1. Insert")
    print("2. Search")
    print("3. Delete")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        key = int(input("Enter key: "))
        value = input("Enter value: ")
        ht.insert(key, value)
    elif choice == 2:
        key = int(input("Enter key to search: "))
        ht.search(key)
    elif choice == 3:
        key = int(input("Enter key to delete: "))
        ht.delete(key)
    elif choice == 4:
        ht.display()
    elif choice == 5:
        print("Program terminated.")
        break
    else:
        print("Invalid choice.")
'''
    ),
    "7": (
        "Hash Table Linear Probing",
        '''SIZE = 10
EMPTY = None
DELETED = "DELETED"

class HashTable:
    def __init__(self):
        self.table = [EMPTY] * SIZE

    def hash_function(self, key):
        return key % SIZE

    def insert(self, key):
        index = self.hash_function(key)
        first_deleted = -1

        for i in range(SIZE):
            pos = (index + i) % SIZE

            if self.table[pos] == key:
                print("Key already exists.")
                return

            if self.table[pos] == DELETED and first_deleted == -1:
                first_deleted = pos

            if self.table[pos] is EMPTY:
                if first_deleted != -1:
                    pos = first_deleted
                self.table[pos] = key
                print("Key inserted successfully.")
                return

        if first_deleted != -1:
            self.table[first_deleted] = key
            print("Key inserted successfully.")
        else:
            print("Hash table is full.")

    def search(self, key):
        index = self.hash_function(key)

        for i in range(SIZE):
            pos = (index + i) % SIZE

            if self.table[pos] is EMPTY:
                break

            if self.table[pos] == key:
                print("Key found at index", pos)
                return

        print("Key not found.")

    def delete(self, key):
        index = self.hash_function(key)

        for i in range(SIZE):
            pos = (index + i) % SIZE

            if self.table[pos] is EMPTY:
                break

            if self.table[pos] == key:
                self.table[pos] = DELETED
                print("Key deleted successfully.")
                return

        print("Key not found.")

    def display(self):
        print("\\nHash Table:")
        for i in range(SIZE):
            value = self.table[i]
            if value is EMPTY:
                print(i, ":", "EMPTY")
            elif value == DELETED:
                print(i, ":", "DELETED")
            else:
                print(i, ":", value)


ht = HashTable()

while True:
    print("\\n1. Insert")
    print("2. Search")
    print("3. Delete")
    print("4. Display")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        key = int(input("Enter key to insert: "))
        ht.insert(key)
    elif choice == "2":
        key = int(input("Enter key to search: "))
        ht.search(key)
    elif choice == "3":
        key = int(input("Enter key to delete: "))
        ht.delete(key)
    elif choice == "4":
        ht.display()
    elif choice == "5":
        print("Program terminated.")
        break
    else:
        print("Invalid choice.")
'''
    ),
    "8": (
        "Graph BFS & DFS",
        '''from collections import deque

adj_list = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'E'],
    'D': ['B'],
    'E': ['B', 'C']
}

vertices = ['A', 'B', 'C', 'D', 'E']

adj_matrix = [
    [0, 1, 1, 0, 0],
    [1, 0, 0, 1, 1],
    [1, 0, 0, 0, 1],
    [0, 1, 0, 0, 0],
    [0, 1, 1, 0, 0]
]

def BFS(start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    print("BFS Traversal:", end=" ")

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbour in adj_list[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)

    print()

def DFS(start):
    visited = set()

    def dfs_visit(node):
        visited.add(node)
        print(node, end=" ")

        index = vertices.index(node)

        for i in range(len(vertices)):
            if adj_matrix[index][i] == 1:
                neighbour = vertices[i]

                if neighbour not in visited:
                    dfs_visit(neighbour)

    print("DFS Traversal:", end=" ")
    dfs_visit(start)
    print()

BFS('A')
DFS('A')
'''
    ),
    "9": (
        "Binary Search Tree",
        '''class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        elif data > root.data:
            root.right = self.insert(root.right, data)
        else:
            print("Duplicate value not allowed.")

        return root

    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True
        elif key < root.data:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

    def min_value_node(self, root):
        current = root
        while current.left is not None:
            current = current.left
        return current

    def delete(self, root, key):
        if root is None:
            return root

        if key < root.data:
            root.left = self.delete(root.left, key)
        elif key > root.data:
            root.right = self.delete(root.right, key)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

            temp = self.min_value_node(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    def display(self, root):
        if root is not None:
            self.display(root.left)
            print(root.data, end=" ")
            self.display(root.right)


tree = BST()

while True:
    print("\\n\\n1. Insert")
    print("2. Delete")
    print("3. Search")
    print("4. Display")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        data = int(input("Enter value to insert: "))
        tree.root = tree.insert(tree.root, data)
    elif choice == '2':
        key = int(input("Enter value to delete: "))
        if tree.search(tree.root, key):
            tree.root = tree.delete(tree.root, key)
            print("Node deleted successfully.")
        else:
            print("Value not found.")
    elif choice == '3':
        key = int(input("Enter value to search: "))
        if tree.search(tree.root, key):
            print("Value found.")
        else:
            print("Value not found.")
    elif choice == '4':
        print("Inorder Traversal:", end=" ")
        tree.display(tree.root)
    elif choice == '5':
        print("Program terminated.")
        break
    else:
        print("Invalid choice.")
'''
    )
}

print("\n=== Menu ===")
for k, (title, _) in CODES.items():
    print(f"{k}. {title}")

choice = input("\nEnter number (1-9): ").strip()

if choice not in CODES:
    os.system("cls" if os.name == "nt" else "clear")
    print("Invalid choice!")
    sys.exit(1)

os.system("cls" if os.name == "nt" else "clear")

_, code = CODES[choice]
nb_file = "Untitled1.ipynb"

notebook = {
    "cells": [
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": code.splitlines(True)
        }
    ],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 4
}

with open(nb_file, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=2)

env = os.environ.copy()
runtime_dir = os.path.join(tempfile.gettempdir(), "jupyter_runtime_fix")
os.makedirs(runtime_dir, exist_ok=True)
env["JUPYTER_RUNTIME_DIR"] = runtime_dir

subprocess.run([sys.executable, "-m", "notebook", nb_file], env=env)