class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        check = set(nums)
        return not len(check) == len(nums)