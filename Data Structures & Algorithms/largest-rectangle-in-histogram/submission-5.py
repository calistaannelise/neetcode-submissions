class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = deque()
        ret = -1
        for i, h in enumerate(heights):
            if not stack:
                stack.append((i, h))
            else:
                iPrev, hPrev = stack[-1]
                if hPrev < h:
                    stack.append((i, h))
                elif hPrev > h:
                    while stack and hPrev > h:
                        iPrev, _ = stack.pop()
                        ret = max(ret, hPrev * (i - iPrev))
                        if stack:
                            _, hPrev = stack[-1]
                    
                    stack.append((iPrev, h))

        while stack:
            i, h = stack.pop()
            ret = max(ret, h * (len(heights) - i))

        return ret