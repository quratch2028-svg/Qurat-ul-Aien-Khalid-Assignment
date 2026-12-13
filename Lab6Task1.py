# Hash Table using Chaining

class Chaining:
    def __init__(self, size):
        self.size = size
        self.table = [[] for i in range(size)]

    def insert(self, key, value):
        index = key % self.size
        self.table[index].append((key, value))

    def search(self, key):
        index = key % self.size

        for item in self.table[index]:
            if item[0] == key:
                return item[1]

        return None

    def display(self):
        print("Chaining:")
        for i in range(self.size):
            print(i, self.table[i])


# Hash Table using Linear Probing

class LinearProbing:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size

    def insert(self, key, value):
        index = key % self.size

        while self.table[index] is not None:
            if self.table[index][0] == key:
                self.table[index] = (key, value)
                return

            index = (index + 1) % self.size

        self.table[index] = (key, value)

    def search(self, key):
        index = key % self.size
        start = index

        while self.table[index] is not None:
            if self.table[index][0] == key:
                return self.table[index][1]

            index = (index + 1) % self.size

            if index == start:
                break

        return None

    def display(self):
        print("Linear Probing:")
        print(self.table)


# Testing

c = Chaining(5)

c.insert(10, "Ali")
c.insert(15, "Ahmed")
c.insert(20, "Sara")

c.display()
print("Search:", c.search(15))


l = LinearProbing(5)

l.insert(10, "Ali")
l.insert(15, "Ahmed")
l.insert(20, "Sara")

l.display()
print("Search:", l.search(15))