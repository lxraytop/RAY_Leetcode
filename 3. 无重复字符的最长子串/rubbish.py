class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxl = 0
        n = len(s)
        for i in range(n):
            for j in range(i + 1, n + 1):
                a = s[i:j]
                if len(set(a)) == len(a): #判断重复
                    maxl = max(maxl, len(a))
        return maxl
#纯垃圾写法