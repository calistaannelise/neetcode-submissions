class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        check = {}
        ret = []
        for i, num in enumerate(nums):
            diff = target - num
            if diff in check:
                ret.append(check.get(diff))
                ret.append(i)
                return ret
            else:
                check[num] = i
        return []