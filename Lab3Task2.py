def simulate(trucks, bays):
    available = [0] * bays
    total_wait = 0

    for arrival in trucks:
        bay = available.index(min(available))

        start = max(arrival, available[bay])

        wait = start - arrival
        total_wait += wait

        available[bay] = start + 5

    return total_wait / len(trucks)


trucks = [0, 2, 4, 6, 8, 10, 12, 14]

print("1 Bay Average Waiting:", simulate(trucks, 1))
print("2 Bays Average Waiting:", simulate(trucks, 2))
print("3 Bays Average Waiting:", simulate(trucks, 3))