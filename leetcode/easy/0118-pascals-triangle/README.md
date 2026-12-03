# Q2. Pascal's Triangle

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer `numRows`.

Return the first `numRows` of  **Pascal's triangle**.

In  **Pascal's triangle**, each number is the sum of the two numbers directly above it and the first and last number on each row must be equal to 1, as shown below:

 

Original
Python3
 **Example 1:** 

```
Input: numRows = 5
Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

```

 **Example 2:** 

```
Input: numRows = 1
Output: [[1]]

```

 

 **Constraints:** 

- 1 <= numRows <= 30

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 18.09%)  
**Memory:** 19.3 MB (beats 12.25%)  
**Submitted:** 2026-12-03T06:38:48.250Z  

```py
class Solution:
    def generate(self, numRows: int) -> list[list[int]]:

        triangle = [[1]]

        for r in range(1, numRows):
            prev = triangle[-1]
            row = [1]
            for j in range(1, r):
                row.append(prev[j - 1] + prev[j])

            row.append(1)
            triangle.append(row)
        return triangle
        
```

---

[View on LeetCode](https://leetcode.com/problems/pascals-triangle/)