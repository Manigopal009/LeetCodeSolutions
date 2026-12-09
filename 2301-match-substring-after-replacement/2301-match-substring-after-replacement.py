from collections import defaultdict


class Solution:

    def matchReplacement(
        self, s: str, sub: str, mappings: list[list[str]]
    ) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        # Map each old character to the set of characters it can become
        can_map: dict[str, set[str]] = defaultdict(set)
        for old_ch, new_ch in mappings:
            can_map[old_ch].add(new_ch)

        # Try every possible starting index in s for a substring of length m
        for start in range(n - m + 1):
            matched = True
            for j in range(m):
                src = sub[j]
                target = s[start + j]
                if src != target and target not in can_map[src]:
                    matched = False
                    break
            if matched:
                return True

        return False