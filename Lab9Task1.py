class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    if node is None:
        return 0
    return node.height


def balance(node):
    if node is None:
        return 0
    return height(node.left) - height(node.right)


def update(node):
    node.height = 1 + max(height(node.left),
                          height(node.right))


def right_rotate(y):
    x = y.left
    temp = x.right

    x.right = y
    y.left = temp

    update(y)
    update(x)

    return x


def left_rotate(x):
    y = x.right
    temp = y.left

    y.left = x
    x.right = temp

    update(x)
    update(y)

    return y


def insert(root, key):
    if root is None:
        return Node(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    update(root)
    b = balance(root)

    # LL Case
    if b > 1 and key < root.left.key:
        return right_rotate(root)

    # RR Case
    if b < -1 and key > root.right.key:
        return left_rotate(root)

    # LR Case
    if b > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # RL Case
    if b < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def inorder(root):
    if root:
        inorder(root.left)
        print(root.key, end=" ")
        inorder(root.right)


def is_balanced(root):
    if root is None:
        return True

    return (abs(balance(root)) <= 1
            and is_balanced(root.left)
            and is_balanced(root.right))


root = None

for key in [30, 20, 10, 25, 40, 50]:
    root = insert(root, key)
    print("Inserted:", key,
          "Balanced:", is_balanced(root))

print("Inorder Traversal:")
inorder(root)

print("\nTree Height:", height(root))