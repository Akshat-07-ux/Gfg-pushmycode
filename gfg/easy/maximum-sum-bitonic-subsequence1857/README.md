# Maximum Sum Bitonic Subsequence

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array  **arr[]** of n integers. A subsequence of arr[] is called Bitonic if it first strictly increases and then strictly decreases. Find the maximum sum bitonic subsequence.

 **Examples:** 

```
Input : arr[] = [80, 60, 30, 40, 20, 10]
Output : 210
Explanation : Here the sequence is strinctly decreasing, so sum is 210.
```

```
Input : arr[] = [1, 15, 51, 45, 33, 100, 12, 18, 9]
Output : 194
Explanation : A bitonic subsequence first increases and then decreases. Some valid bitonic subsequences are:
{1, 51, 9}
{1, 51, 100, 18, 9}
{1, 15, 51, 100, 18, 9}
{1, 15, 45, 100, 12, 9}
The maximum sum bitonic subsequence is: {1, 15, 51, 100, 18, 9} is 194.
```

```
Input : arr[] = [10, 10, 10]
Output : 10
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T04:54:11.839Z  

```py
class Solution:
    def maxSumBS(self, arr):
        # code here
        rank = {v: i + 1 for i, v in enumerate(sorted(set(arr)))}
        def run(seq):
            bit, out = [0] * (len(rank) + 1), []
            
            for x in seq:
                r, best, cur = rank[x] - 1, 0, x
                while r > 0:
                    best, r = max(best, bit[r]), r & (r - 1)
                    
                cur += best
                r = rank[x]
                while r < len(bit):
                    bit[r], r = max(bit[r], cur), r + (r & -r)
                out.append(cur)
                
            return out
        return max(a + b - x for a, b, x in zip(run(arr), run(arr[::-1])[::-1], arr))
            
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/maximum-sum-bitonic-subsequence1857/1)