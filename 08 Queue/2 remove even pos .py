from collections import deque
def remove_even (q):
    n=len(q)
    for i in range(n):
        if i%2==0: q.popleft()
        else:
            q.append(q.popleft())
def display(q):
    n = len(q)
    for i in range(n):
        x = q[0]
        print(x)
        q.popleft()
        q.append(x)
q = deque()
q.append(5)       
q.append(50)      
q.append(500)      
q.append(5000)

display(q)
remove_even(q)
display(q)