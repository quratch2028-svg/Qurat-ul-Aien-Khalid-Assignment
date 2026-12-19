import time
import random
import sys

sys.setrecursionlimit(10000)


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    if root is None:
        return Node(key)

    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)

    return root


def search(root, key):
    while root:
        if key == root.key:
            return True
        elif key < root.key:
            root = root.left
        else:
            root = root.right

    return False


# Balanced BST from sorted data
def build_balanced(arr):
    if not arr:
        return None

    mid = len(arr) // 2
    root = Node(arr[mid])

    root.left = build_balanced(arr[:mid])
    root.right = build_balanced(arr[mid + 1:])

    return root


# Smaller BST for practical runtime
n = 1000

bst = None

for i in range(n):
    bst = insert(bst, i)

# Balanced tree for comparison
balanced = build_balanced(list(range(n)))

# Dictionary with one million keys
data = dict.fromkeys(range(1000000))

key = random.randint(0, n - 1)

start = time.perf_counter()
search(bst, key)
print("BST Search Time:",
      time.perf_counter() - start)

start = time.perf_counter()
search(balanced, key)
print("Balanced Tree Search Time:",
      time.perf_counter() - start)

start = time.perf_counter()
key in data
print("Dictionary Search Time:",
      time.perf_counter() - start)