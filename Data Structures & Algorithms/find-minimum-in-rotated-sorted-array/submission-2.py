class Solution:
    def findMin(self, nums: List[int]) -> int:
        hi = len(nums) - 1
        lo = 0

        while lo < hi:
            mid = lo + (hi - lo) // 2
            num = nums[mid]
            
            if num > nums[hi]:
                lo = mid + 1
            elif num < nums[hi]:
                hi = mid
        return nums[hi]