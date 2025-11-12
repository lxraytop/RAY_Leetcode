#逆向双指针
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        p1, p2 = m - 1, n - 1
        tail = m + n - 1
        while p1 >= 0 or p2 >= 0:
            if p1 == -1:
                nums1[tail] = nums2[p2]
                p2 -= 1
            elif p2 == -1:
                nums1[tail] = nums1[p1]
                p1 -= 1
            elif nums1[p1] > nums2[p2]:
                nums1[tail] = nums1[p1]
                p1 -= 1
            else:
                nums1[tail] = nums2[p2]
                p2 -= 1
            tail -= 1
nums1 = [1,2,3,0,0,0]
nums2 = [2,5,6]
Solution().merge(nums1,3,nums2,3)
print(nums1)
"""
nums1的后半部分是空的，可以直接覆盖而不会影响结果。因此可以指针设置为从后向前遍历，每次取两者之中的较大者放进 nums1的最后面。
思路：
1. 初始化两个指针p1,p2，分别指向nums1和nums2的末尾。
2. 遍历指针，如果p1指针指向的元素大于p2指针指向的元素，则将p1指针指向的元素放入nums1的末尾，并将p1指针向前移动一位；如果p2指针指向的元素大于p1指针指向的元素，则将p2指针指向的元素放入nums1的末尾，并将p2指针向前移动一位。
3. 直到p1指针和p2指针都指向nums1的开头，则结束循环。
时间复杂度：O(m+n)
空间复杂度：O(1)
"""