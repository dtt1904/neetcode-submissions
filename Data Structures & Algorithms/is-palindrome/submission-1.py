class Solution:
    def isPalindrome(self, s: str) -> bool:
        st = ""
        for i in s:
            if i.isalnum():
                st = st + i
        st = st.lower()
        i = 0
        j = len(st)-1
        while i<j:
            if st[i]==st[j]:
                i = i + 1
                j = j - 1
            else: 
                return False
        return True