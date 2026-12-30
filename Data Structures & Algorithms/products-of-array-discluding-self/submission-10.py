class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num0 = 0
        ret = []
        sign = 1

        sum = 1
        for num in nums:
            if num != 0:
                sum *= num
            else:
                num0 += 1
        if num0 > 1:
            return [0] * len(nums)
        elif num0 == 1:
            for num in nums:
                if num == 0:
                    ret.append(sum)
                else:
                    ret.append(0)
        else:
            for num in nums:
                ret.append(sum // num)
        return ret