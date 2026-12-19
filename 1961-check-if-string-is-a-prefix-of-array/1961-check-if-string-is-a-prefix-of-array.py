class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # Length-Guided Concatenation
        target_len = len(s)
        current_len = 0
        
        for i, word in enumerate(words):
            current_len += len(word)
            
            # Only join and check when lengths match
            if current_len == target_len:
                return "".join(words[:i + 1]) == s
            
            # Stop early if accumulated length exceeds target
            if current_len > target_len:
                return False
                
        return False
