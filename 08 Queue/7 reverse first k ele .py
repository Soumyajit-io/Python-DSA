from collections import deque
q = deque()
q.append(1)
q.append(2)
q.append(3)
q.append(4)
q.append(5)
print(q)

st = []
k =3
n = len(q)
for _ in range(k):
    st.append(q.popleft())

for _ in range(k):
    q.append(st.pop())


for _ in range(n-k):
    q.append(q.popleft())
print(q)