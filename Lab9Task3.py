# LL Rotation
root = None

for key in [30, 20, 10]:
    root = insert(root, key)

print("LL Rotation Root:", root.key)


# RR Rotation
root = None

for key in [10, 20, 30]:
    root = insert(root, key)

print("RR Rotation Root:", root.key)


# LR Rotation
root = None

for key in [30, 10, 20]:
    root = insert(root, key)

print("LR Rotation Root:", root.key)


# RL Rotation
root = None

for key in [10, 30, 20]:
    root = insert(root, key)

print("RL Rotation Root:", root.key)