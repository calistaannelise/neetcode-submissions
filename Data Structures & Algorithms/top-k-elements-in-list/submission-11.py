class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        max_heap = []
        for num, freq in count.items():
            heapq.heappush(max_heap, (freq, num))
            if len(max_heap) > k:
                heapq.heappop(max_heap)
        return [heapq.heappop(max_heap)[1] for _ in range(k)]