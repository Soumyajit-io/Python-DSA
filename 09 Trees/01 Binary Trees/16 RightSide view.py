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
    def nthlevel(self,root,n,curr,l):
        if root==None: return 
        if curr==n:
            l[curr] = root.val
        self.nthlevel(root.left,n,curr+1,l)
        self.nthlevel(root.right,n,curr+1,l)
    def levelTraversal(self,root):
        n = self.maxlevel(root)
        l = [0]*n
        for i in range(0,n):
            self.nthlevel(root,i,0,l)
        return l

    def rightSideView(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        return self.levelTraversal(root)

        