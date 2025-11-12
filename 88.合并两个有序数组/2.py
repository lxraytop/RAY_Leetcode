#双指针
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        sorted = []
        p1, p2 = 0, 0   # 两个指针分别指向两个数组的起始位置
        while p1 < m or p2 < n:   # 只要还有元素未处理就继续
            #情况1：nums1已用完
            if p1 == m:
                sorted.append(nums2[p2])
                p2 += 1
            #情况2：nums2已用完
            elif p2 == n:
                sorted.append(nums1[p1])
                p1 += 1
            #情况3：nums1和nums2都未用完，比较大小
            elif nums1[p1] < nums2[p2]:
                sorted.append(nums1[p1])
                p1 += 1
            else:
                sorted.append(nums2[p2])
                p2 += 1
        nums1[:] = sorted
nums1 = [1,2,3,0,0,0]
nums2 = [2,5,6]
Solution().merge(nums1,3,nums2,3)
print(nums1)
"""
将两个数组看作队列，每次从两个数组头部取出比较小的数字放到结果中
时间复杂度：O(m+n)。
指针移动单调递增，最多移动 m+n 次，因此时间复杂度为 O(m+n)。
空间复杂度：O(m+n)。
需要建立长度为 m+n 的中间数组 sorted。
"""