from collections import deque

q = deque()

# q.append(5)       # push / enqueue
# q.popleft()       # pop / dequeue

# q[0]              # front / peek
# q[-1]             # rear

# len(q)            # size

not q             # empty? 

q.append(5)       # push / enqueue
q.append(50)       # push / enqueue
q.append(500)       # push / enqueue
q.append(5000)       # push / enqueue
def display(q):
    n = len(q)
    for i in range(n):
        x = q[0]
        print(x)
        q.popleft()
        q.append(x)

def reverse_using_stack (q):
    l = []
    n = len(q)
    for i in range(n):
        x = q.popleft()
        l.append(x)
    for i in range(n):
        q.append(l.pop())


display(q)
reverse_using_stack(q)
display(q)
