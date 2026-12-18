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

def preorder(r):
    if r == None: return 
    print(r.val,end='')
    preorder(r.left)
    preorder(r.right)


def inorder(r):
    if r == None: return 
    inorder(r.right)
    print(r.val,end='')
    inorder(r.left)


def postorder(r):
    if r == None: return 
    postorder(r.left)
    postorder(r.right)
    print(r.val,end='')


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
preorder(a)
print("\n")
inorder(a)
print("\n")
postorder(a)

# 124536