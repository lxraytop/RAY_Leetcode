class Solution:
    #O(n)
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        last = {}    
        left = 0
        maxl = 0

        for right in range(len(s)):
            ch = s[right]

            if ch in last and last[ch] >= left:
                left = last[ch] + 1

            last[ch] = right
            maxl = max(maxl, right - left + 1)

        return maxl