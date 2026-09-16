class Solution:
    def maxPalindromes(self, s: str, k: int) -> int:
        count = 0
        i = 0
        n = len(s)
        
        while i <= n - k:
            sub_k = s[i:i+k]
            if sub_k == sub_k[::-1]:
                count += 1
                i += k          
            elif i + k < n:
                sub_k1 = s[i:i+k+1]
                if sub_k1 == sub_k1[::-1]:
                    count += 1
                    i += k + 1 
                else:
                    i += 1
            else:
                i += 1
                
        return count