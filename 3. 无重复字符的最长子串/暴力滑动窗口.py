class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        left = 0
        maxl = 0

        for right in range(len(s)):
            while s[right] in s[left:right]:
                left += 1
            maxl = max(maxl, right - left + 1)

        return maxl