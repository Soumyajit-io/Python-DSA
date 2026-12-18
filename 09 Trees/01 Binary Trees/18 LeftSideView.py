
class Solution:
    def maxlevel(self, root):
        if root ==None:
            return 0
        return 1 + max(self.maxlevel(root.left),self.maxlevel(root.right))

    def preorder(self,root,level, l):
        if root ==None: return 
        l[level] = root.data
        self.preorder(root.right,level+1,l)
        self.preorder(root.left,level+1,l)
        return
    def leftView(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        n = self.maxlevel(root)
        l = [0]*n
        self.preorder(root,0,l)
        return l