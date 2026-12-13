import heapq

# FIFO Queue
fifo = []

fifo.append("Truck 1")
fifo.append("Truck 2")
fifo.append("Truck 3")

print("FIFO Order:")

while fifo:
    print(fifo.pop(0))


# Priority Queue
priority_queue = []

heapq.heappush(priority_queue, (-3, "Perishable Truck"))
heapq.heappush(priority_queue, (-1, "Normal Truck"))
heapq.heappush(priority_queue, (-2, "Urgent Truck"))

print("\nPriority Order:")

while priority_queue:
    priority, truck = heapq.heappop(priority_queue)
    print(truck)