class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    r2, c2 = r, c

                    # Find bottom boundary
                    while r2 + 1 < m and land[r2 + 1][c] == 1:
                        r2 += 1

                    # Find right boundary
                    while c2 + 1 < n and land[r][c2 + 1] == 1:
                        c2 += 1

                    # Mark the entire rectangle as visited
                    for i in range(r, r2 + 1):
                        for j in range(c, c2 + 1):
                            land[i][j] = 0

                    res.append([r, c, r2, c2])

        return res