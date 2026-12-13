class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)

        for i in range(1, len(chars), 2):
            base = chars[i - 1]
            step = int(chars[i])
            chars[i] = chr(ord(base) + step)

        return "".join(chars)