import random

size = 101

for load in [0.5, 0.7, 0.9]:

    table = [None] * size

    total_items = int(size * load)
    collisions = 0

    numbers = random.sample(range(10000), total_items)

    for num in numbers:

        index = num % size

        while table[index] is not None:
            collisions += 1
            index = (index + 1) % size

        table[index] = num

    print("Load Factor:", load)
    print("Collisions:", collisions)
    print()