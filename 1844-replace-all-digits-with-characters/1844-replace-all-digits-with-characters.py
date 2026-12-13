class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []
        for i, ch in enumerate(s):
            if i % 2 == 0:
                res.append(ch)
            else:
                prev_char = s[i - 1]
                shift_val = int(ch)
                res.append(chr(ord(prev_char) + shift_val))
        return "".join(res)