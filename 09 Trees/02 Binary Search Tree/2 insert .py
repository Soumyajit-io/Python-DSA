# Iterative way 


class Solution(object):
    def insertIntoBST(self, root, val):
        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
        """
        if root ==None:
            return TreeNode(val)
        t = root
        f= True
        while(f):
            f= False
            if t.val<val and t.right!= None:
                t=t.right
                f= True 
            elif t.val>val and t.left!= None:
                t=t.left
                f= True
        if t.val<val :
                t.right=TreeNode(val)
        elif t.val>val :
                t.left = TreeNode(val)
        
        return root



# +++++++mistake+++++++++++++
# i dont know why
class Solution(object):
    def insertIntoBST(self, root, val):
        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
        """
        if root==None : return TreeNode(val)
        if root.val<val:
            if root.right ==None:
                root.right = TreeNode(val)
                return root
            else:
                return self.insertIntoBST(root.right,val)
        else:
            if root.left ==None:
                root.left = TreeNode(val)
                return root
            else:
                return self.insertIntoBST(root.left,val)
        return root
            
# +++++++++++++++++++++++++++++

# ============Correct========
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def insertIntoBST(self, root, val):
        if root is None:
            return TreeNode(val)
        curr = root
        while True:
            if val < curr.val:
                if curr.left is None:
                    curr.left = TreeNode(val)
                    break
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = TreeNode(val)
                    break
                curr = curr.right
        return root
                


        """
        :type root: Optional[TreeNode]
        :type val: int
        :rtype: Optional[TreeNode]
        """
        
# +++++++++++++++++++++