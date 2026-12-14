class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mp = {}
        l = 0
        res = 0
        
        for r, el in enumerate(s):
            if el in mp:
                l = max(mp[el] + 1, l)
            mp[el] = r
            res = max(res, r - l + 1)
        return res