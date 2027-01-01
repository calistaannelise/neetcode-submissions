class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}
        self.dfs(coins, amount, cache)
        if amount not in cache or cache[amount] == 10000000000:
            return -1
        return cache[amount]


    def dfs(self, coins, amount, cache):
        if amount == 0:
            cache[amount] = 0
            return 0
        if amount < 0:
            return 10000000000
        if amount in cache:
            return cache[amount]
        res = 10000000000
        for coin in coins:
            res = min(res, 1 + self.dfs(coins, amount - coin, cache))
        cache[amount] = res
        return res
