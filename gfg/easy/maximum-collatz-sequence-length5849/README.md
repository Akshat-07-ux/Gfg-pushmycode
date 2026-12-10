# Longest Collatz Sequence

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Starting with any positive integer  **n**, we define the Collatz sequence corresponding to  **n** as the numbers formed by the following operations:

- If n is even, n -> n/2
- If n is odd,   n -> 3n +1 

It is conjectured but not yet proven that no matter which positive integer we start with; we always end up with 1.
For example, 10 -> 5  -> 16  -> 8  -> 4  -> 2  -> 1. You have to give the maximum collatz sequence length among all the numbers from  **1** to  **n** (both included).

 **Examples :** 

```
Input: n = 1
Output: 1
Explanation: Here n can have only one value 1.
```

```
Input: n = 3
Output: 8
Explanation: For n = 3 we need to check sequence length when sequence starts with 1, 2, and 3.
when sequence starts with 1, it's : 1, length = 1
when sequence starts with 2, it's : 2 -> 1, length = 2
when sequence starts with 3, it's : 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1, length = 8.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-10T09:32:59.281Z  

```py
class Solution:
    def collatzLength(self, n: int) -> int:
        # code here
        memo = {1: 1}
        
        def get_l(x: int) -> int:
            if x in memo:
                return memo[x]
            if x % 2 == 0:
                length = 1 + get_l(x // 2)
                
            else:
                length = 1 + get_l(3 * x + 1)
            memo[x] = length
            return length
            
        best = 0
        
        for start in range(1, n + 1):
            cur = get_l(start)
            if cur > best:
                best = cur
        return best
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/maximum-collatz-sequence-length5849/1)