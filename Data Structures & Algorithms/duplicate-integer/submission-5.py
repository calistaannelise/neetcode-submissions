class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # check = set(nums)
        # return not len(check) == len(nums)
        check = set()
        for num in nums:
            if num in check:
                return True
            check.add(num)
        return False