'''
Definition for Node
class Node:
    def __init__(self, val):
        self.data = val
        self.right = None
        self.left = None
'''

class Solution:
    def leftboundary(self,r,l):
        if r==None: return
        if r.left==None and r.right==None: return
        l.append(r.data)
        self.leftboundary(r.left,l)
        if r.left==None: self.leftboundary(r.right,l)
        
    def innerboundary(self,r,l):
        if r ==None: return
        if r.left==None and r.right== None: l.append(r.data)
        self.innerboundary(r.left,l)
        self.innerboundary(r.right,l)
        
    def rightboundary(self,r,l):
        if r==None: return
        if r.left==None and r.right==None: return
        self.rightboundary(r.right,l)
        if r.right==None: self.rightboundary(r.left,l)
        l.append(r.data)
        
    def boundaryTraversal(self, root):
        l =[]
        if root==None: return l
        l.append(root.data)
        if root.left is None and root.right is None:
            return l
        self.leftboundary(root.left,l)
        self.innerboundary(root,l)
        self.rightboundary(root.right,l)
        return l
        
        # [1, 3, 4, 2]