from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n = len(s)
        m = len(t)

        if n == m == 1:
            return s if s == t else ""
         

        counts = Counter(t)
        remaining = m
        
        i = 0
        j = 0

        result = (i, j), n + 1

        for j, ch in enumerate(s):
            if counts[ch] > 0:
                remaining -= 1
            counts[ch] -= 1
        
            while remaining == 0:
                curr = j - i + 1
                if curr < result[1]:
                    result = (i, j+1), curr
                counts[s[i]] += 1
                if counts[s[i]] == 1:
                    remaining += 1
                i += 1

        start, end = result[0]
        return s[start:end]
                    
                

        
        