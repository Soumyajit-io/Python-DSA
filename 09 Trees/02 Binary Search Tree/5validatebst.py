# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isValidBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        def inorder(r,l):
            if r==None: return None
            inorder(r.right,l)
            l.append(r.val)
            inorder(r.left,l)
        l = []
        inorder(root,l)
        print(l)
        for i in range(len(l)-1):
            if l[i]>=l[i+1]:
                return False
        return True