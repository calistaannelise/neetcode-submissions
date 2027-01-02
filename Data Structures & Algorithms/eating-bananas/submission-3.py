class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        hi = max(piles)
        lo = 1

        while lo < hi:
            mid = (hi - lo) // 2 + lo
            total = 0
            for p in piles:
                total += -(-p // mid)

            if total <= h:
                hi = mid
            else:
                lo = mid + 1
        return lo