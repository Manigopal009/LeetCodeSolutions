class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Record illumination ranges using a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # Step 2: Sweep left to right and greedily add bulbs
        active = 0
        covered_until = -1
        added = 0

        for i in range(n):
            active += diff[i]
            if active == 0 and i > covered_until:
                added += 1
                covered_until = i + 2  # Placing at i + 1 covers [i, i + 1, i + 2]

        return added