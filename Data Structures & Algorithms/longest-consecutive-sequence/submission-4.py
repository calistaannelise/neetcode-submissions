class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        checked = set()
        ret = 0
        for num in nums:
            if num - 1 not in numSet and num not in checked:
                soFar = 0
                checked.add(num)
                while num in numSet:
                    soFar += 1
                    num += 1
                ret = max(ret, soFar)
        return ret