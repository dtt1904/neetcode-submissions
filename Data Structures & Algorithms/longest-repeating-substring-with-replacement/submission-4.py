class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        i=j=0
        m = 0
        hashmap = {}
        while j<len(s):
            if s[j] in hashmap:
                hashmap[s[j]]+=1
            else:
                hashmap[s[j]]=1
            if j-i+1-max(hashmap.values()) <= k:
                m = max(m, j-i+1)
                j += 1
            elif j-i+1-max(hashmap.values()) > k:
                hashmap[s[i]]-=1
                hashmap[s[j]]-=1
                i += 1
        return m
