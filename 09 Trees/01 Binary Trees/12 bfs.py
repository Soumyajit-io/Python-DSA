from collections import deque

class TreeNode:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None





def bfs(r):
    q = deque()
    q.append(r)
    while(len(q)):
        temp = q.popleft()
        print(temp.val)
        if temp.left!= None: q.append(temp.left)
        if temp.right!= None: q.append(temp.right)



a = TreeNode(1)
b = TreeNode(2)
c = TreeNode(3)
d = TreeNode(4)
e = TreeNode(5)
f = TreeNode(6)
a.left=b
a.right =c
b.left = d
b.right = e
c.left= f  
print("\n")
bfs(a)