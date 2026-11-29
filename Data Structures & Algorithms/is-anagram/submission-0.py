class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        h1 = dict()

        for i in range(0, len(s)):
            h1[s[i]] = h1.get(s[i], 0) + 1
            h1[t[i]] = h1.get(t[i], 0) - 1

        return not any(h1.values())