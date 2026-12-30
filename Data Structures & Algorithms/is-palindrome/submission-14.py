class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re
        s_new = s.lower().strip()
        res = []
        for char in s_new:
            if char.isalnum():
                res.append(char)
        return res == res[::-1]
        