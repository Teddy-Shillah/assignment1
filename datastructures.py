
# Data Structures Review Codes

from collections import deque

# ------------------------------
# 1. Array (Python List)
# ------------------------------
print("\n--- Array ---")
fruits = ["apple", "banana", "cherry"]

fruits.append("mango")   # Add item
fruits.remove("banana")  # Remove item

print("Fruits:", fruits)
print("First fruit:", fruits[0])


# ------------------------------
# 2. Stack (LIFO)
# ------------------------------
print("\n--- Stack Example ---")
stack = []

# Push
stack.append(10)
stack.append(20)
stack.append(30)
print("Stack after pushes:", stack)

# Pop
stack.pop()
print("Stack after pop:", stack)


# ------------------------------
# 3. Queue (FIFO)
# ------------------------------
print("\n--- Queue---")
queue = deque()

# Enqueue
queue.append("A")
queue.append("B")
queue.append("C")
print("Queue:", queue)

# Dequeue
queue.popleft()
print("Queue after dequeue:", queue)



# 4. Linked List

print("\n--- Linked List ---")

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.display()



# 5. Binary Tree

print("\n--- Binary Tree---")

class TreeNode:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.key = key

def inorder(root):
    if root:
        inorder(root.left)
        print(root.key, end=" ")
        inorder(root.right)

root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)
root.left.left = TreeNode(3)

print("Inorder traversal:")
inorder(root)
print()

# 6. Sorting (Bubble Sort)

print("\n--- Sorting (Bubble Sort) ---")

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

arr = [64, 34, 25, 12, 22, 11, 90]
print("Original array:", arr)
bubble_sort(arr)
print("Sorted array:", arr)
