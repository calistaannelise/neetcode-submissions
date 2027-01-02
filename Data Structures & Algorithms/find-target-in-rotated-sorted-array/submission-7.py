class Solution:
    def search(self, nums: List[int], target: int) -> int:
        loMin = 0
        hiMin = len(nums) - 1

        while loMin < hiMin:
            mid = loMin + (hiMin-loMin)//2
            num = nums[mid]

            if num > nums[hiMin]:
                loMin = mid + 1
            elif num < nums[hiMin]:
                hiMin = mid
        print(loMin)
        lo = 0
        hi = len(nums) - 1

        if target <= nums[hi]:
            lo = loMin
        else:
            hi = loMin
        
        while lo <= hi:
            mid = lo + (hi - lo) // 2
            num = nums[mid]
            if num == target:
                return mid
            elif num < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1