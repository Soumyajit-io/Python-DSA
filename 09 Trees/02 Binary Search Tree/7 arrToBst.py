# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def helper(self,nums,lo, hi):
        if lo> hi: return None
        mid = lo + (hi-lo)//2
        r = TreeNode(nums[mid])
        r.left=self.helper(nums,lo,mid-1)
        r.right=self.helper(nums,mid+1,hi)
        return r
    def sortedArrayToBST(self, nums):
        """
        :type nums: List[int]
        :rtype: Optional[TreeNode]
        """
        n = len(nums)
        return self.helper(nums,0,n-1)