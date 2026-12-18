class Solution(object):
    def preorder(self,root,l,temp):
        if root==None: return
        temp+= "->"+str(root.val)
        if root.left==None and root.right== None:
            l.append(temp[2:])
            return
        self.preorder(root.left,l,temp)
        self.preorder(root.right,l,temp)

    def binaryTreePaths(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[str]
        """
        l = []
        self.preorder(root,l,"")
        return l 