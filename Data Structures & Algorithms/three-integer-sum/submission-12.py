class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # -4, -1, -1, 0, 1, 2
        ret = []
        nums.sort()
        i = 0
        while i <= len(nums) - 3:
            target = 0 - nums[i]
            l = i + 1
            r = len(nums) - 1

            while l < r:
                if nums[l] + nums[r] < target:
                    l += 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                elif nums[l] + nums[r] > target:
                    r -= 1
                    while r > l and nums[r+1] == nums[r]:
                        r -= 1
                else:
                    ret.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while r > l and nums[r] == nums[r+1]:
                        r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
            i += 1
            while i <= (len(nums) - 3) and nums[i] == nums[i-1]:
                i += 1
        return ret
                
