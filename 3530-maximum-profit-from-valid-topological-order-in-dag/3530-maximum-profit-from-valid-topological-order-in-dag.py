class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Special case: no dependencies -> sort scores ascending
        if not edges:
            return sum(s * (i + 1) for i, s in enumerate(sorted(score)))

        # need[v] is a bitmask of all prerequisite nodes u where u -> v
        need = [0] * n
        for u, v in edges:
            need[v] |= (1 << u)

        full_mask = 1 << n
        dp = [-1] * full_mask
        dp[0] = 0

        for mask in range(full_mask):
            cur = dp[mask]
            if cur == -1:
                continue

            pos = mask.bit_count() + 1
            for i in range(n):
                bit = 1 << i
                # If node i is not yet visited and all prerequisites are satisfied
                if not (mask & bit) and (mask & need[i]) == need[i]:
                    nxt = mask | bit
                    val = cur + score[i] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[full_mask - 1]