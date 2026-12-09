class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # Boolean Mapping Array + Sliding Window
        mapped = [[False] * 128 for _ in range(128)]

        for old, new in mappings:
            mapped[ord(old)][ord(new)] = True

        n = len(s)
        m = len(sub)

        for start in range(n - m + 1):

            valid = True

            for j in range(m):
                target = sub[j]
                current = s[start + j]

                if target != current and not mapped[ord(target)][ord(current)]:
                    valid = False
                    break

            if valid:
                return True

        return False
