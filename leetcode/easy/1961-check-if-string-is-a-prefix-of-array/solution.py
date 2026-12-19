class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        buf = []
        target = len(s)

        for w in words:
            buf.append(w)

            cur = "".join(buf)
            if cur == s:
                return True
            if len(cur) > target:
                return False
        return False