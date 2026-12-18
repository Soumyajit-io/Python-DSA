class Solution(object):
    def frequencySort(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        d = {}
        for i in nums:
            d[i] = d.get(i,0)+1
        l = []
        import heapq
        for key,v in d.items():
            heapq.heappush(l,[v,-key])
        ans = []
        while l :
            f,v = heapq.heappop(l)
            ans.extend([-v]*f)
        return ans