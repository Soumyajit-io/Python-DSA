# construct the tree with givern arr using bfs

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

def construct(l):
    n =len(l)
    q= deque()
    r = TreeNode(l[0])
    q.append(r)

    i,j = 1,2
    while(len(q) and i<n):
        temp = q.popleft()

        if l[i]!=None:
            le = TreeNode(l[i])
        else:
            le =None
        if j!=n and l[j]!=None:
            ri = TreeNode(l[j])
        else:
            ri =None

        temp.left = le
        temp.right = ri

        if le!=None: q.append(le)
        if ri!=None: q.append(ri)

        i+=2
        j+=2


    return r


arr = [1,2,3,4,5,None,6,None,None,7,8,9]
root = construct(arr)
bfs(root)
