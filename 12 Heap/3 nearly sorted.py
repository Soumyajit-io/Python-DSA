import heapq

class Solution:
    def nearlySorted(self, arr, k):  
        heap = []
        idx = 0

        for i in arr:
            heapq.heappush(heap, i)
            if len(heap) > k:
                arr[idx] = heapq.heappop(heap)
                idx += 1

        for _ in range(k):
            arr[idx] = heapq.heappop(heap)
            idx += 1
