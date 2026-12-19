import heapq

tasks = []

# Add tasks with priorities
heapq.heappush(tasks, (3, "Homework"))
heapq.heappush(tasks, (1, "Exam Preparation"))
heapq.heappush(tasks, (2, "Assignment"))

print("Task Execution Order:")

while tasks:
    priority, task = heapq.heappop(tasks)
    print(priority, task)