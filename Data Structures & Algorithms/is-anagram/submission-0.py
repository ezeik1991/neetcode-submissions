class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter
        s_c = Counter(s)
        t_c = Counter(t)

        # for key in set(s_c.keys()) | set(t_c.keys()):
        #     if s_c[key] != t_c[key]:
        #         return False
        # return True
        return s_c == t_c
        