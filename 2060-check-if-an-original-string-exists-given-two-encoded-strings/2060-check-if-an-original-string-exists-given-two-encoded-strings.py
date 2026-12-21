from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        def parse_numbers(s: str, start: int) -> list[tuple[int, int]]:
            """Return (value, next_index) for all prefixes of a digit run."""
            res = []
            val = 0
            i = start
            while i < len(s) and s[i].isdigit():
                val = val * 10 + int(s[i])
                i += 1
                res.append((val, i))
            return res

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # 1. Expand digits in s1 when s1 has no extra wildcards (diff <= 0)
            if i < n and s1[i].isdigit() and diff <= 0:
                for val, nxt in parse_numbers(s1, i):
                    if dfs(nxt, j, diff + val):
                        return True
                return False

            # 2. Expand digits in s2 when s2 has no extra wildcards (diff >= 0)
            if j < m and s2[j].isdigit() and diff >= 0:
                for val, nxt in parse_numbers(s2, j):
                    if dfs(i, nxt, diff - val):
                        return True
                return False

            # 3. Consume a character in s2 against s1's wildcard balance
            if diff > 0:
                return j < m and dfs(i, j + 1, diff - 1)

            # 4. Consume a character in s1 against s2's wildcard balance
            if diff < 0:
                return i < n and dfs(i + 1, j, diff + 1)

            # 5. diff == 0: both sides are at letters, so they must match
            return i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)