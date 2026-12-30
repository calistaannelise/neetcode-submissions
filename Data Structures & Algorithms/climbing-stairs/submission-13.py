class Solution:
    def climbStairs(self, n: int) -> int:
        return self.climb(0, n, {})

    def climb(self, step: int, n: int, cache) -> int:
        if step > n:
            return 0
        if step == n:
            return 1
        
        if cache.get(step, -1) == -1:
            cache[step] = self.climb(step + 1, n, cache) + self.climb(step+2, n, cache)
        return cache[step]

        