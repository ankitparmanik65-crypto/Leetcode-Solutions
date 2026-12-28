class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark coverage intervals of existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # Compute prefix sums and greedily place new bulbs
        lit = 0
        added_bulbs = 0
        i = 0
        
        # Precompute prefix sum status for each position
        is_lit = [False] * n
        for idx in range(n):
            lit += diff[idx]
            is_lit[idx] = lit > 0

        while i < n:
            if is_lit[i]:
                i += 1
            else:
                # Place an additional bulb at i + 1 to cover [i, i + 1, i + 2]
                added_bulbs += 1
                i += 3

        return added_bulbs