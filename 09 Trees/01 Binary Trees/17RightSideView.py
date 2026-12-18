# ===== Optimised way ======
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxlevel(self, root):
        if root ==None:
            return 0
        return 1 + max(self.maxlevel(root.left),self.maxlevel(root.right))
    
    def preorder(self,root,level, l):
        if root ==None: return 
        l[level] = root.val
        self.preorder(root.left,level+1,l)
        self.preorder(root.right,level+1,l)
    def rightSideView(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        n = self.maxlevel(root)
        l = [0]*n
        self.preorder(root,0,l)
        return l