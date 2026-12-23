class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Hash map
        map_s_to_t = {}
        map_t_to_s = {}

        for c1, c2 in zip(s, t):
            # Check if c1 already maps to a different character
            if c1 in map_s_to_t and map_s_to_t[c1] != c2:
                return False
            # Check if c2 is already mapped from a different character
            if c2 in map_t_to_s and map_t_to_s[c2] != c1:
                return False

            map_s_to_t[c1] = c2
            map_t_to_s[c2] = c1

        return True