class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        m, n = len(s), len(t)
        if m > n:
            return False

        left = [-1] * m
        j = 0

        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            left[i] = j
            j += 1

        if left[-1] != -1:
            return True

        right = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1
        
        for k in range(m):
            prev_end = -1 if k == 0 else left[k - 1]
            if k > 0 and prev_end == -1:
                continue

            next_start = n if k == m - 1 else right[k + 1]
            if k < m - 1 and next_start == -1:
                continue

            if prev_end + 1 < next_start:
                return True

        return False