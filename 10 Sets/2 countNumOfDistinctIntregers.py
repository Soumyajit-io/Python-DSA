class Solution(object):
    def countDistinctIntegers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def reversed(x):
            rev = 0
            while(x>0):
                rev = (rev*10) + (x%10)
                x = x//10
            return rev
        s = set()
        for i in nums:
            s.add(i)
            s.add(reversed(i))
        return len(s)