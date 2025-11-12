# 极速解法
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:

        for i in range(n):
            nums1[m+i]=nums2[i]
        """
        可以直接nums1[m:] = nums2
        """
        nums1.sort()

"""
时间复杂度：O((m+n)log(m+n))
空间复杂度：O(log(m+n))
"""