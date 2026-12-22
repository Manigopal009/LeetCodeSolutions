from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Count frequencies of each character
        counts = sorted(Counter(s).values())
        
        # Number of distinct characters we need to eliminate
        to_remove = len(counts) - k
        
        # If we already have at most k distinct characters, no deletions needed
        if to_remove <= 0:
            return 0
            
        # Delete the least frequent characters
        return sum(counts[:to_remove])