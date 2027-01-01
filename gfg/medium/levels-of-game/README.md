# Levels Of Game

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are playing a game. At each level of the game, you have to choose one of the roads to go to the next level. Initially, you have **h** amount of health and **m** amount of money.

- If you take the first road then health decreases by 20 and money increase by 5. 
- If you take the second road then your health decreases by 5 and money decrease by 10.
- If you take the third road then your health increases by 3 and money increase by 2.

Determine the **maximum** number of levels that can be completed such that no two consecutive levels use the same road, and the game terminates as soon as health or money becomes ≤ 0.

 **Examples:** 

```
Input: h = 2, m = 10
Output: 2
Explanation: For the first level, we can only choose R3(5, 12)-> R2(0, 2) game ends as we cannot choose any more roads.
``` ```
Input: h = 20, m = 8
Output: 6
Explanation: For the first level, we can choose R3(23,10)-> R1(3,15)-> R3(6,17)-> R2(1,7)-> R3(4,9)-> R1(-16, 14) game ends as we cannot choose any more roads.
```

 **Constraints:** 1 ≤ h, m ≤ 800

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2027-01-01T06:40:25.973Z  

```py
class Solution:
    def maxLevel(self, h, m):
        # code here
        moves= ((-20, 5), (-5, -10), (3,2))
        memo = {}
        
        def dfs(hp, gold, last):
            key = (hp, gold, last)
            
            if key in memo:
                return memo[key]
                
                
            best = 0
            for road, (dh, dm) in enumerate(moves):
                if road == last:
                    continue
                
                nh, nm = hp + dh, gold + dm
                if nh <= 0 or nm <= 0:
                    steps = 1
                    
                else:
                    steps = 1 + dfs(nh, nm, road)
                    
                if steps > best:
                    best = steps
                    
            memo[key] = best
            return best
            
        return dfs(h, m, -1)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/levels-of-game/1)