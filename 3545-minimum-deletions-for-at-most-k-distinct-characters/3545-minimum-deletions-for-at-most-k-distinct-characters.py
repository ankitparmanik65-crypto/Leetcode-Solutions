class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Frequency Conting
        freq = sorted(Counter(s).values())
        
        if len(freq) <= k:
            return 0
        
        return sum(freq[:len(freq) - k])
