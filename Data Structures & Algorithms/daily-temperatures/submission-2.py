class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = deque()

        for i, temp in enumerate(temperatures):
            if not stack:
                stack.append((temp, i))
            else:
                prevTemp, prevI = stack[-1]
                while stack and prevTemp < temp:
                    res[prevI] = i - prevI
                    stack.pop()
                    if stack:
                        prevTemp, prevI = stack[-1]
                stack.append((temp, i))
        
        return res