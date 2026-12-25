class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # The pattern of all bulbs is completely determined by the first 3 bulbs
        n = min(n, 3)
        
        if presses == 0:
            return 1
        if presses == 1:
            return [2, 3, 4][n - 1]
        if presses == 2:
            return [2, 4, 7][n - 1]
            
        # For 3 or more presses, all 2^n states of the first n bulbs are reachable
        return 1 << n
