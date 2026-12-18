def display(r):
    if r == None: return 
    print(r.val)
    display(r.left)
    display(r.right)


class TreeNode:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None


        #   a
        #  / \
        #  b   c
        # /\   /
        # d e f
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
display(a)
     