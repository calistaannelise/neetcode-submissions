class Solution:
    def numDecodings(self, s: str) -> int:
        if s.startswith("0"):
            return 0
        # either 1 or 2 digits
        cache = {}
        return self.count(s, 0, cache)

    def count(self, s: str, i: int, cache) -> int:
        if i == len(s):
            return 1
        elif i > len(s):
            return 0
        if s[i] == "0":
            return 0
        if i in cache:
            return cache[i]
        
        total = self.count(s, i+1, cache)
        if i+1 < len(s) and ((s[i] == "1" and "0" <= s[i+1] <= "9") or (s[i] == "2" and "0" <= s[i+1] <= "6")):
            total += self.count(s, i+2, cache)
        cache[i] = total
        return cache[i]