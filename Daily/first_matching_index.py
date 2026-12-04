class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        start, end = 0, len(s) - 1
        while start <= end:
            if s[start] == s[end]:
                return start
            start += 1
            end -= 1
        return -1
        
