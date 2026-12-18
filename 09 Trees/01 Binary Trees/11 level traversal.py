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

def lvltra(r,n):
    if r == None: return 
    if n==1:
        print(r.val)
        return
    lvltra(r.left,n-1)
    lvltra(r.right,n-1)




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
# fins number of level
# and run a run from 1 to n
lvltra(a,1)
lvltra(a,2)
lvltra(a,3)
