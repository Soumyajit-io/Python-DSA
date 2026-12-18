class CircularQueue:

    def __init__(self, capacity):
        self.arr = [None] * capacity
        self.capacity = capacity

        self.front = 0      
        self.rear = -1
        self.size = 0

    def enqueue(self, value):

        if self.size == self.capacity:
            return False

        self.rear = (self.rear + 1) % self.capacity
        self.arr[self.rear] = value

        self.size += 1
        return True

    def dequeue(self):

        if self.size == 0:
            return False

        self.arr[self.front] = None
        self.front = (self.front + 1) % self.capacity

        self.size -= 1
        return True

    def peek_front(self):

        if self.size == 0:
            return None

        return self.arr[self.front]

    def peek_rear(self):

        if self.size == 0:
            return None

        return self.arr[self.rear]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity