class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        ret = (0, 0)
        count_t = defaultdict(int)
        for c in t:
            count_t[c] += 1
        
        count_s = defaultdict(int)
        l, r = 0, 0
        while r < len(t):
            count_s[s[r]] += 1
            r += 1

        need = 0
        for c in count_t:
            if c in count_s:
                if count_s.get(c) < count_t.get(c):
                    need += count_t.get(c) - count_s.get(c)
            else:
                need += count_t.get(c)

        if need == 0:
            return s[:len(t)]
        else:
            while l < r and r < len(s):
                count_s[s[r]] += 1
                if s[r] in count_t and count_s[s[r]] <= count_t[s[r]]:
                    need -= 1
                
                r += 1
                if need == 0:
                    while need == 0:
                        count_s[s[l]] -= 1
                        if s[l] in count_t and count_s[s[l]] < count_t[s[l]]:
                            need += 1
                        l += 1
                    if ret == (0, 0):
                        ret = (l-1, r)
                    else:
                        ret = (l-1, r) if (r - (l-1)) < (ret[1] - ret[0]) else ret

        return s[ret[0]:ret[1]]


