# Given a binary array nums and an integer k, return the maximum number of consecutive 1's in the array if you can flip at most k 0's.

class Solution(object):
    def longestOnes(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        i=j=flip=0
        maxlen = 0
        while j<n:
            if nums[j]==1 :
                j+=1
            else:
                if flip<k:
                    flip+=1
                    j+=1
                else:
                    lenn = j-i
                    maxlen=max(maxlen,lenn)
                    while nums[i]==1:
                        i+=1
                    i+=1
                    j+=1 
        lenn = j-i
        maxlen=max(maxlen,lenn)
        return maxlen
                    