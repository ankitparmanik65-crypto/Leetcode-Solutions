class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        if m > n:
            return False

        i0 = 0  # Matched characters without replacement
        i1 = 0  # Matched characters with one replacement

        for c in t:
            if i1 < m and s[i1] == c:
                i1 += 1

            i1 = max(i1, i0 + 1)

            if i0 < m and s[i0] == c:
                i0 += 1

            if i1 == m:
                return True

        return i1 == m
 