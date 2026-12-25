# Count Cyclic Paths

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a  **triangular pyramid**  with its vertices marked as  **O, A, B and C**  and a number  **N**, the task is to find the number of ways such that a person starting from the origin  **O**  initially, reaches back to the origin in **N** steps. In a single step, a person can go to any of its adjacent vertices.

 **Example 1:** 

```
Input:
N = 1
Output: 0
Explanation: The minimum length of
a cyclic path is 2.

```

 **Example 2:** 

```
Input:
N = 2
Output: 3
Explanation: The three paths are :
O-A-O, O-B-O, O-C-O
```

 **Your Task:** You don't need to read input or print anything. Your task is to complete the function  **countPaths()**  which takes an integer N as input parameter and returns the number of possible paths. Since the answer may be big, return it modulo  **(10^9+7)**. 

 **Expected Time Complexity:** O(N) **Expected Auxiliary Space:** O(1)

 **Constraints:** 1 ≤ N ≤ 106

## Solution

**Language:** Python  
**Runtime:** 0.97 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T12:06:18.403Z  

```py
class Solution:
    def countPaths (self, N):
        # code here 
        mod = 10**9 + 7
        ato = 1
        atot = 0
        
        for _ in range(N):
            nxto = (3 * atot) % mod
            nxtot = (ato + 2 * atot) % mod
            ato, atot = nxto, nxtot
            
        return ato
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/count-cyclic-paths--170647/1)