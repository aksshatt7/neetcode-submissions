class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_s = dict()
        seen_t = dict()
        if len(s) != len(t):
            return False
        for i in range(0, len(s)):
            if s[i] not in seen_s:
                seen_s[s[i]] = 1
            else:
                seen_s[s[i]] += 1
            if t[i] not in seen_t:
                seen_t[t[i]] = 1
            else:
                seen_t[t[i]] += 1
        return seen_s == seen_t