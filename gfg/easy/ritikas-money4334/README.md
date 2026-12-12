# Max Profit with Money Exchange using  n/2, n/3, and n/4

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Ritika has a coin worth  **n**  dollars.  she can exchange any coin worth  **n**  at the bank into three separate coins worth n/2, n/3, and n/4 (each value rounded down, i.e., integer division). She keeps exchanging coins wherever it results in profit.

Find the maximum total amount of money Ritika can end up with.

 **Examples:** 

```
Input: n = 5
Output: 5
Explanation: 5 => 5 / 2 + 5 / 3 + 5 / 4 = 2 + 1 + 1 = 4 (< 5), so exchanging gives a loss. 
Hence, the maximum amount she can have is 5 itself (no exchange).

```

```
Input: n = 12
Output: 13
Explanation: 12 => 12 / 2 + 12 / 3 + 12 / 4 = 6 + 4 + 3 = 13 (> 12), so she exchanges. 
None of 6, 4, or 3 can be exchanged further for profit. 
Hence, the maximum amount is 13.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-12T13:08:49.486Z  

```py

class Solution:
    def maxExchangeMoney(self, n):
        memo = {}

        def solve(x):
            if x < 12:
                return x

            if x in memo:
                return memo[x]

            memo[x] = max(x, solve(x // 2) + solve(x // 3) + solve(x // 4))
            return memo[x]

        return solve(n)

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/ritikas-money4334/1)