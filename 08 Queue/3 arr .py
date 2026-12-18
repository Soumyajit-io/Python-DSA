class Queue:
    def __init__(self, capacity):
        self.arr = [None] * capacity
        self.capacity = capacity
        self.front = 0
        self.rear = -1
        self.size = 0

    def enqueue(self, x):
        if self.size == self.capacity:
            print("Queue is full")
            return

        self.rear += 1
        self.arr[self.rear] = x
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            print("Queue is empty")
            return

        x = self.arr[self.front]
        self.front += 1
        self.size -= 1
        return x

    def peek(self):
        if self.size == 0:
            return None
        return self.arr[self.front]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity