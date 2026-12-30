from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # 1. Count occurrences of each string
        freq = Counter(arr)
        
        # 2. Traverse arr in original order to find the kth distinct string
        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s
                    
        # 3. Fewer than k distinct strings exist
        return ""