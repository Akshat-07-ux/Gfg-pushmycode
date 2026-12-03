from math import factorial
class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        
        digits = [str(i) for i in range(1, n + 1)]
        k -= 1
        ans = []

        for rem in range(n, 0, -1):
            block = factorial(rem - 1)
            idx = k // block
            ans.append(digits.pop(idx))
            k %= block

        return "".join(ans)