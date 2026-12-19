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


def delete(root, key):
    if root is None:
        return None

    if key < root.key:
        root.left = delete(root.left, key)

    elif key > root.key:
        root.right = delete(root.right, key)

    else:
        # No left child
        if root.left is None:
            return root.right

        # No right child
        if root.right is None:
            return root.left

        # Two children
        temp = root.right

        while temp.left:
            temp = temp.left

        root.key = temp.key
        root.right = delete(root.right, temp.key)

    return root


def inorder(root):
    if root:
        inorder(root.left)
        print(root.key, end=" ")
        inorder(root.right)


root = None

for key in [50, 30, 70, 20, 40, 60, 80, 65]:
    root = insert(root, key)

print("Original Tree:")
inorder(root)

root = delete(root, 20)
print("\nAfter Leaf Deletion:")
inorder(root)

root = delete(root, 60)
print("\nAfter One Child Deletion:")
inorder(root)

root = delete(root, 50)
print("\nAfter Two Children Deletion:")
inorder(root)