class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        total = len(nums1) + len(nums2)
        n = total // 2
        mid1, mid2 = 0, 0
        
        n1, n2, i = 0, 0, 0
        
        while i <= n:
            mid2 = mid1
            if nums1 and nums2 and n1 < len(nums1) and n2 < len(nums2):
                if nums1[n1] <= nums2[n2]:
                    mid1 = nums1[n1]
                    n1 += 1
                else:
                    mid1 = nums2[n2]
                    n2 += 1
            elif not nums1 or n1 >= len(nums1):
                mid1 = nums2[n2]
                n2 += 1
            elif not nums2 or n2 >= len(nums2):
                mid1 = nums1[n1]
                n1 += 1
            i += 1
        
        if total % 2 == 0:
            return (mid1 + mid2) / 2.0
        
        return float(mid1)


