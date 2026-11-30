class Solution:
    def isPalindrome(self, s: str) -> bool:
        m = ""
        for x in s:
            if x.isalnum():
                m+= x.lower()
        
        l, r = 0, len(m)-1
        while l<=r:
            if m[l] != m[r]:
                return False
            l+=1
            r-=1
        return True
        