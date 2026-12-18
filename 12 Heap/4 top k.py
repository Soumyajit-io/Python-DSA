class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        d = {}
        for i in nums:
            d[i] = d.get(i,0)+1
        l = []
        import heapq
        for key,v in d.items():
            heapq.heappush(l,[v,key])
            if len(l)>k:
                heapq.heappop(l)
        # print(l)
        ans = [x[1] for x in l]
        return ans

        