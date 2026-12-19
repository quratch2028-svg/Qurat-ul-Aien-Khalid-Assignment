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


def height(root):
    if root is None:
        return 0

    return 1 + max(height(root.left),
                   height(root.right))


root = None

for i in range(1, 21):
    root = insert(root, i)

print("Height of BST:", height(root))