class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashset = set()
        i=j=0
        m = 0
        while j<len(s):
            if s[j] not in hashset:
                m = max(m, j-i+1)
                hashset.add(s[j])
                j+=1
            else:
                hashset.remove(s[i])
                i+=1
        return m
            