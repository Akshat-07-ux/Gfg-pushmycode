class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        mod = 10**9 + 7
        k = len(arr)

        a = [x % mod for x in arr]

        prod = 1
        zeros = 0

        for x in a:
            if x == 0:
                zeros += 1
            else:
                prod = (prod * x) % mod

        for i in range(n - k + 1):
            val = 0 if zeros else prod

            old = a[i % k]
            a[i % k] = val

            if old == 0:
                zeros -= 1
            else:
                prod = (prod * pow(old, mod - 2, mod)) % mod

            if val == 0:
                zeros += 1
            else:
                prod = (prod * val) % mod

        return a[n % k]