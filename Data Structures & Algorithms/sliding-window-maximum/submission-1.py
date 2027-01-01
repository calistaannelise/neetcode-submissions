class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        ret = []
        maxHeap = []

        l, r = 0, 0
        for r in range(k):
            heapq.heappush(maxHeap, (-nums[r], r))
        
        while r < len(nums):
            val, idx = maxHeap[0]
            while maxHeap and (idx < l or idx > r):
                heapq.heappop(maxHeap)
                val, idx = maxHeap[0]
            ret.append(-val)

            r += 1
            l += 1
            if (r < len(nums)):
                heapq.heappush(maxHeap, (-nums[r], r))
        return ret