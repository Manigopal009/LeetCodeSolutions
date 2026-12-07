class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        s = list(hamsters)
        buckets = 0

        for i in range(n):
            if s[i] == 'H':
                # Already fed by a bucket placed at i - 1
                if i > 0 and s[i - 1] == 'B':
                    continue

                # Prefer placing bucket at i + 1 so it can also feed i + 2
                if i + 1 < n and s[i + 1] == '.':
                    s[i + 1] = 'B'
                    buckets += 1
                # Otherwise place bucket at i - 1 if empty
                elif i > 0 and s[i - 1] == '.':
                    s[i - 1] = 'B'
                    buckets += 1
                else:
                    return -1

        return buckets