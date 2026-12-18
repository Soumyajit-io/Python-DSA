
import heapq

# Create an empty heap
heap = []

# PUSH: Insert elements
heapq.heappush(heap, 30)
heapq.heappush(heap, 10)
heapq.heappush(heap, 50)
heapq.heappush(heap, 20)
heapq.heappush(heap, 5)

print("Heap:", heap)

# PEEK: Get smallest element
print("Top element:", heap[0])

# POP: Remove smallest element
removed = heapq.heappop(heap)
print("Removed:", removed)

# PUSH multiple elements
heapq.heappush(heap, 15)

# HEAPIFY: Convert list into heap
arr = [40, 10, 30, 5, 20]
heapq.heapify(arr)
print("Heapified:", arr)

# POP all elements in sorted order
while heap:
    print(heapq.heappop(heap))
