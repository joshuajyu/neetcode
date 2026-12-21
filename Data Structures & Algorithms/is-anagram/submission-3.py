class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_charcount = dict()
        t_charcount = dict()
        for c in s:
            s_charcount[c] = s_charcount.get(c, 0) + 1
        for c in t:
            t_charcount[c] = t_charcount.get(c, 0) + 1
        return s_charcount == t_charcount