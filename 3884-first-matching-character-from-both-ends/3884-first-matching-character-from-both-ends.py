class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        s=s.strip()
        for i in range(0,len(s)):
            if s[i]==s[len(s)-i-1]:
                return i
        else:
            return -1
      

        