class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        ret = ""
        count_t = defaultdict(int)
        for c in t:
            count_t[c] += 1
        
        count_s = defaultdict(int)
        l, r = 0, 0
        while r < len(t):
            count_s[s[r]] += 1
            r += 1

        if self.checker(count_s, count_t):
            return s[:len(t)]
        else:
            while l < r and r < len(s):
                count_s[s[r]] += 1
                r += 1
                if self.checker(count_s, count_t):
                    while self.checker(count_s, count_t):
                        count_s[s[l]] -= 1
                        l += 1
                    if ret == "":
                        ret = s[l-1:r]
                    else:
                        ret = s[l-1:r] if (r - (l-1)) < len(ret) else ret

        return ret
    
    def checker(self, count_s, count_t) -> bool:
        for char, freq in count_t.items():
            if char not in count_s or freq > count_s.get(char):
                return False
        return True