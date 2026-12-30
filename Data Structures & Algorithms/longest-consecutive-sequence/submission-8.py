class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        ret = 0
        for num in numSet:
            if num - 1 not in numSet:
                soFar = 1
                while num+1 in numSet:
                    soFar += 1
                    num += 1
                ret = max(ret, soFar)
        return ret
