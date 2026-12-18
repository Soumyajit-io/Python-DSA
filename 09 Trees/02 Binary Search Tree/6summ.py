# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    summ=0
    def helper(self,r):
        if r ==None: return None
        self.helper(r.right)
        self.summ+=r.val
        r.val =self.summ 
        self.helper(r.left)
        return r

    def bstToGst(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: Optional[TreeNode]
        """
        return self.helper(root)