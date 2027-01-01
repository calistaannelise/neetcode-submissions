class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        queue = deque(coins)
        seen = set()
        ret = 0
        while queue:
            ret += 1
            for _ in range(len(queue)):
                curr = queue.popleft()
                seen.add(curr)
                if curr == amount:
                    return ret
                elif curr < amount:
                    for coin in coins:
                        new = curr + coin
                        if new <= amount and new not in seen:
                            seen.add(new)
                            queue.append(new)
        return -1
                    
        