class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # prefix_end[i] = smallest index in t where s[0..i] finishes matching, or m if impossible
        prefix_end = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            prefix_end[i] = j
            j += 1

        # Already a subsequence without any replacement (0 replacements)
        if prefix_end[n - 1] < m:
            return True

        # suffix_start[i] = largest index in t where s[i..n-1] starts matching, or -1 if impossible
        suffix_start = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suffix_start[i] = j
            j -= 1

        # Check replacing s[i] with a character placed at some index in t
        # strictly between the end of s[0..i-1] and the start of s[i+1..n-1]
        for i in range(n):
            left_last = -1 if i == 0 else prefix_end[i - 1]
            right_first = m if i == n - 1 else suffix_start[i + 1]

            # Both left prefix and right suffix must be valid matches
            if left_last == m or right_first == -1:
                continue

            # At least one index in t must exist strictly between left_last and right_first
            if left_last + 1 < right_first:
                return True

        return False