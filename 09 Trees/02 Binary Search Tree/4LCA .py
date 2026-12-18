class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        # If both targets are smaller, search the left subtree
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
            
        # If both targets are larger, search the right subtree
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
            
        # Current root is the split point (the LCA)
        return root
        