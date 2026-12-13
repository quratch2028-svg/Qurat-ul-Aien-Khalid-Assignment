# Array Stack
class ArrayStack:
    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            return self.stack.pop()

    def display(self):
        print("Array Stack:", self.stack)


# Linked Stack
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedStack:
    def __init__(self):
        self.top = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            print("Stack is empty")
        else:
            value = self.top.data
            self.top = self.top.next
            return value

    def display(self):
        temp = self.top
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()


# Testing
s1 = ArrayStack()
s1.push(10)
s1.push(20)
s1.push(30)
s1.display()
print("Popped:", s1.pop())

s2 = LinkedStack()
s2.push(10)
s2.push(20)
s2.push(30)
s2.display()
print("Popped:", s2.pop())